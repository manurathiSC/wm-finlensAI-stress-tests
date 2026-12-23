"""
S3 Vectors + OpenAI embeddings client.

Provides the core query layer used by all MCP tools:
  - embed()          → OpenAI text-embedding-3-large (3072-dim)
  - query_indexes()  → semantic search across S3 Vector indexes
  - list_s3_runs()   → discover available runs via S3 source bucket
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor, as_completed

import boto3
from openai import OpenAI

from app.mcp_server.config import (
    AWS_IAM_ROLE_ARN,
    AWS_PROFILE,
    AWS_REGION,
    OPENAI_DIRECT_API_KEY,
    S3_SOURCE_BUCKET,
    S3_SOURCE_PREFIX,
    S3_VECTOR_BUCKET,
    S3_VECTOR_BUCKET_BROKER,
    S3_VECTOR_BUCKET_NEWS,
    S3_VECTOR_BUCKET_PRESENTATION,
)

EMBED_MODEL = "text-embedding-3-large"
EMBED_DIM = 3072
EMBED_BATCH_SIZE = 100

# API-mode run_name pattern: {TICKER}_Q{n}FY{yy}_{hex_ann_id}
_API_RUN_RE = re.compile(r"^([A-Z0-9]+)_(Q\d)(FY\d{2})_([a-f0-9]+)$")

# ---------------------------------------------------------------------------
# Lazy-initialised clients (one per process)
# ---------------------------------------------------------------------------

_openai_client: OpenAI | None = None
_s3v_client = None
_s3_client = None


def _get_openai() -> OpenAI:
    global _openai_client
    if _openai_client is None:
        if not OPENAI_DIRECT_API_KEY:
            raise RuntimeError("OPENAI_DIRECT_API_KEY is not set")
        _openai_client = OpenAI(api_key=OPENAI_DIRECT_API_KEY)
    return _openai_client


def _aws_session() -> boto3.Session:
    session = boto3.Session(
        profile_name=AWS_PROFILE or None,
        region_name=AWS_REGION or None,
    )

    # If a cross-account IAM role is configured, assume it
    if AWS_IAM_ROLE_ARN:
        sts = session.client("sts")
        assumed_role = sts.assume_role(
            RoleArn=AWS_IAM_ROLE_ARN,
            RoleSessionName="wm-finlensai-mcp",
        )
        credentials = assumed_role["Credentials"]
        return boto3.Session(
            aws_access_key_id=credentials["AccessKeyId"],
            aws_secret_access_key=credentials["SecretAccessKey"],
            aws_session_token=credentials["SessionToken"],
            region_name=AWS_REGION or None,
        )

    return session


def _reset_clients() -> None:
    """Clear cached boto3 clients so they are re-created on the next call.

    Call this whenever AWS raises an ExpiredTokenException so that fresh
    (assumed-role) credentials are obtained automatically.
    """
    global _s3v_client, _s3_client
    _s3v_client = None
    _s3_client = None


def _get_s3v():
    global _s3v_client
    # When using an IAM role, credentials are short-lived — always recreate
    # the client so we pick up a fresh token after expiry.
    if _s3v_client is None or AWS_IAM_ROLE_ARN:
        _s3v_client = _aws_session().client("s3vectors")
    return _s3v_client


def _get_s3():
    global _s3_client
    # Same reasoning as _get_s3v(): don't cache when using assumed-role creds.
    if _s3_client is None or AWS_IAM_ROLE_ARN:
        _s3_client = _aws_session().client("s3")
    return _s3_client


# ---------------------------------------------------------------------------
# Health check
# ---------------------------------------------------------------------------


def check_health() -> dict:
    """
    Lightweight health check for OpenAI and AWS connectivity.

    Returns a dict with:
      - openai_configured: True if OPENAI_DIRECT_API_KEY is set
      - aws_ok: True if AWS credentials work and S3 Vector bucket is reachable
      - aws_error: Error message if AWS check failed, else None
    """
    openai_configured = bool(OPENAI_DIRECT_API_KEY.strip())
    aws_ok = False
    aws_error = None
    try:
        s3v = _get_s3v()
        s3v.list_indexes(vectorBucketName=S3_VECTOR_BUCKET, maxResults=1)
        s3v.list_indexes(vectorBucketName=S3_VECTOR_BUCKET_NEWS, maxResults=1)
        s3v.list_indexes(vectorBucketName=S3_VECTOR_BUCKET_PRESENTATION, maxResults=1)
        s3v.list_indexes(vectorBucketName=S3_VECTOR_BUCKET_BROKER, maxResults=1)
        aws_ok = True
    except Exception as e:
        aws_error = str(e)
    return {
        "openai_configured": openai_configured,
        "aws_ok": aws_ok,
        "aws_error": aws_error,
    }


# ---------------------------------------------------------------------------
# Embedding
# ---------------------------------------------------------------------------


def embed(texts: list[str]) -> list[list[float]]:
    """Embed texts in batches. Returns list of 3072-dim float vectors."""
    if not texts:
        return []
    client = _get_openai()
    embeddings: list[list[float]] = []
    for i in range(0, len(texts), EMBED_BATCH_SIZE):
        batch = texts[i : i + EMBED_BATCH_SIZE]
        resp = client.embeddings.create(model=EMBED_MODEL, input=batch)
        embeddings.extend(item.embedding for item in resp.data)
    return embeddings


# ---------------------------------------------------------------------------
# Vector query
# ---------------------------------------------------------------------------

# Large text fields to strip from results (saves tokens for the calling AI)
# Large text fields to strip from results (saves tokens for the calling AI)
# - orig_raw_chunk: raw transcript text (concall indexes)
# - slide_summary / raw_text: presentation index — slide_summary duplicates `text`
#   for pres_slide and is the parent-slide context for pres_chart/pres_table;
#   raw_text is noisy OCR. Both are used only for embedding, not for display.
_STRIP_FIELDS = {"orig_raw_chunk", "slide_summary", "raw_text"}


def _to_api_filter(filters: dict[str, str | dict]) -> dict | None:
    """Convert a flat {field: value} dict to S3 Vectors filter expression.

    Values can be:
      - str/int/bool  → {"$eq": value}
      - dict          → passed through as-is (e.g. {"$gte": 123, "$lte": 456})
    """
    if not filters:
        return None
    conditions = []
    for k, v in filters.items():
        if isinstance(v, dict):
            conditions.append({k: v})
        else:
            conditions.append({k: {"$eq": v}})
    if len(conditions) == 1:
        return conditions[0]
    return {"$and": conditions}


def query_indexes(
    query_text: str,
    indexes: list[str],
    filters: dict[str, str] | None = None,
    top_k: int = 10,
    bucket_name: str | None = None,
    query_vec: list[float] | None = None,
) -> list[dict]:
    """
    Semantic search across one or more S3 Vector indexes.

    1. Embed query_text (skipped when query_vec is provided)
    2. query_vectors() with server-side metadata filtering in parallel across indexes
    3. Merge and sort by cosine similarity score (descending)
    """
    if filters is None:
        filters = {}

    if bucket_name is None:
        bucket_name = S3_VECTOR_BUCKET

    query_emb = query_vec if query_vec is not None else embed([query_text])[0]
    s3v = _get_s3v()
    api_filter = _to_api_filter(filters)

    def _query_one(index_name: str) -> list[dict]:
        kwargs = dict(
            vectorBucketName=bucket_name,
            indexName=index_name,
            topK=top_k,
            queryVector={"float32": query_emb},
            returnMetadata=True,
            returnDistance=True,
        )
        if api_filter:
            kwargs["filter"] = api_filter
        resp = s3v.query_vectors(**kwargs)
        results = []
        for item in resp.get("vectors", []):
            meta = item.get("metadata", {})
            distance = float(item.get("distance", 1.0))
            result = {
                "score": round(1.0 - distance, 4),
                "index": index_name,
            }
            for k, v in meta.items():
                if k not in _STRIP_FIELDS:
                    result[k] = v
            results.append(result)
        return results

    all_results: list[dict] = []
    if len(indexes) == 1:
        all_results = _query_one(indexes[0])
    else:
        with ThreadPoolExecutor(max_workers=len(indexes)) as pool:
            futures = {pool.submit(_query_one, idx): idx for idx in indexes}
            for future in as_completed(futures):
                all_results.extend(future.result())

    all_results.sort(key=lambda x: x["score"], reverse=True)
    return all_results[:top_k]


# ---------------------------------------------------------------------------
# Run discovery (via S3 source bucket)
# ---------------------------------------------------------------------------


def parse_run_name(run_name: str) -> dict | None:
    """Parse API-mode run_name into {ticker, quarter, fy, ann_id}."""
    m = _API_RUN_RE.match(run_name)
    if m:
        return {
            "ticker": m.group(1),
            "quarter": m.group(2),
            "fy": m.group(3),
            "ann_id": m.group(4),
        }
    return None


def list_s3_runs(ticker: str | None = None) -> list[dict]:
    """
    Discover available runs by scanning Main_*.json files in the S3 source bucket.

    Returns list of dicts: {run_name, ticker, quarter, fy, ann_id}
    Automatically retries once if AWS credentials have expired.
    """
    import botocore.exceptions

    if ticker:
        prefix = f"{S3_SOURCE_PREFIX}/{ticker}/"
    else:
        prefix = f"{S3_SOURCE_PREFIX}/"

    def _scan() -> list[dict]:
        s3 = _get_s3()
        paginator = s3.get_paginator("list_objects_v2")
        runs: list[dict] = []
        seen: set[str] = set()
        for page in paginator.paginate(Bucket=S3_SOURCE_BUCKET, Prefix=prefix):
            for obj in page.get("Contents", []):
                fname = obj["Key"].split("/")[-1]
                if fname.startswith("Main_") and fname.endswith(".json"):
                    run_name = fname[5:-5]  # strip "Main_" and ".json"
                    if run_name in seen:
                        continue
                    parsed = parse_run_name(run_name)
                    if parsed:
                        seen.add(run_name)
                        runs.append({"run_name": run_name, **parsed})
        return runs

    try:
        runs = _scan()
    except botocore.exceptions.ClientError as exc:
        if exc.response["Error"]["Code"] == "ExpiredToken":
            # Credentials expired — reset cached clients and retry once.
            _reset_clients()
            runs = _scan()
        else:
            raise

    runs.sort(key=lambda r: (r["ticker"], r["fy"], r["quarter"]))
    return runs


# ---------------------------------------------------------------------------
# Raw S3 document fetch (non-vector)
# ---------------------------------------------------------------------------


def get_s3_object(bucket: str, key: str) -> dict | None:
    """
    Fetch a raw JSON document from S3 by exact key.

    Returns the parsed JSON dict, or None if the key does not exist.
    Automatically retries once on ExpiredToken.
    """
    import botocore.exceptions

    def _fetch() -> dict | None:
        s3 = _get_s3()
        try:
            resp = s3.get_object(Bucket=bucket, Key=key)
            import json as _json
            return _json.loads(resp["Body"].read().decode("utf-8"))
        except s3.exceptions.NoSuchKey:
            return None
        except botocore.exceptions.ClientError as exc:
            if exc.response["Error"]["Code"] in ("NoSuchKey", "404"):
                return None
            raise

    try:
        return _fetch()
    except Exception as exc:
        import botocore.exceptions as _bce
        if isinstance(exc, _bce.ClientError) and exc.response["Error"]["Code"] == "ExpiredToken":
            _reset_clients()
            return _fetch()
        raise


def get_s3_text(bucket: str, key: str) -> str | None:
    """
    Fetch a raw text document (e.g. a .txt file) from S3 by exact key.

    Returns the decoded UTF-8 string, or None if the key does not exist.
    Use for non-JSON source files (e.g. OverallSummary_*.txt) where
    get_s3_object (JSON-only) would fail. Automatically retries once on ExpiredToken.
    """
    import botocore.exceptions

    def _fetch() -> str | None:
        s3 = _get_s3()
        try:
            resp = s3.get_object(Bucket=bucket, Key=key)
            return resp["Body"].read().decode("utf-8")
        except s3.exceptions.NoSuchKey:
            return None
        except botocore.exceptions.ClientError as exc:
            if exc.response["Error"]["Code"] in ("NoSuchKey", "404"):
                return None
            raise

    try:
        return _fetch()
    except Exception as exc:
        import botocore.exceptions as _bce
        if isinstance(exc, _bce.ClientError) and exc.response["Error"]["Code"] == "ExpiredToken":
            _reset_clients()
            return _fetch()
        raise


def list_s3_prefix(bucket: str, prefix: str) -> list[str]:
    """
    List S3 object keys under a given prefix.

    Returns a list of full S3 key strings. Automatically retries once on ExpiredToken.
    """
    import botocore.exceptions

    def _scan() -> list[str]:
        s3 = _get_s3()
        paginator = s3.get_paginator("list_objects_v2")
        keys: list[str] = []
        for page in paginator.paginate(Bucket=bucket, Prefix=prefix):
            for obj in page.get("Contents", []):
                keys.append(obj["Key"])
        return keys

    try:
        return _scan()
    except botocore.exceptions.ClientError as exc:
        if exc.response["Error"]["Code"] == "ExpiredToken":
            _reset_clients()
            return _scan()
        raise
