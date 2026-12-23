"""
FinLens AI MCP Server — mounted on the FastAPI backend.

Exposes 29 tools in a 3-layer architecture for semantic search and
structured retrieval over financial data from multiple data sources.

===========================================================================
LAYER 0 — SYSTEM  (3)
===========================================================================
  discover_data       — Discover available tickers, quarters, and data types
  get_skill_playbook  — Load analyst workflow playbooks by name
  health_check        — Verify all data source dependencies

===========================================================================
LAYER 1 — DOMAIN DATA: S3 VECTOR  (concall / PPT / news / broker)  (7)
===========================================================================
  filter_vectors        — Metadata-only lookup across all S3 indexes (no semantic ranking)
  get_broker_data       — Analyst ratings, target prices, investment hypotheses
  get_credibility_data  — Walk-The-Talk delivery scorecard (WTT index)
  get_earnings_data     — Earnings call summaries, themes, and transcripts
  get_news_data         — News article themes and sentiment
  get_presentation_data — Investor presentation slides, charts, tables
  get_raw_document      — Full raw JSON documents from S3 (no top_k limit)

===========================================================================
LAYER 1 — DOMAIN DATA: POSTGRESQL  (price data)  (2)
===========================================================================
  get_index_prices  — Daily OHLCV for market indices (NIFTY 50, SENSEX, etc.)
  get_stock_prices  — Daily OHLCV for NSE-listed stocks

  Adding a new DB source: add a new LAYER 1 — DOMAIN DATA section here,
  create a <domain>_client.py alongside pg_client.py, and add PG_<DOMAIN>_*
  vars to config.py.

===========================================================================
LAYER 1 — DOMAIN DATA: POSTGRESQL  (quant scores + fundamentals)  (5)
===========================================================================
  get_factor_leaderboard  — Top/bottom stocks ranked by a single factor score
  get_factor_scores       — Quality/Momentum/RS/Value/STG factor scores per ticker
  get_fundamentals        — Revenue, EPS, margins, ROE, FCF, broker consensus + fwd estimates
  get_shareholding_data   — MF ownership %, pledging, DII/FII flows, eligibility flags
  screen_stocks           — Multi-criteria screener: sector + factor buckets + MF% + mcap

===========================================================================
LAYER 1 — DOMAIN DATA: POSTGRESQL  (market structure)  (5)
===========================================================================
  get_index_constituents  — NSE index membership snapshot (NIFTY 100/500/BANK etc.)
  get_liquidity_profile   — Avg daily turnover and liquidity grade per ticker
  get_stock_eligibility   — Institutional eligibility flags (PTT, MF-SDP, pledge, ROE, SDP)
  get_stock_technicals    — Technical indicators: 52wk dist, RSI, CAGR, drawdown, MAs
  get_surveillance_status — ASM / GSM regulatory surveillance flags per ticker

===========================================================================
LAYER 1 — DOMAIN DATA: POSTGRESQL  (mutual funds)  (3)
===========================================================================
  get_mf_holdings  — Fund holdings (by_fund) and reverse stock MF ownership (by_stock)
  get_mf_nav       — NAV + AUM time series with computed 1M/3M/6M/1Y returns
  get_mf_universe  — Search/filter the mutual fund universe for mf_id discovery

===========================================================================
LAYER 2 — CROSS-DOMAIN ANALYSIS  (4)
===========================================================================
  analyze_divergence    — Management narrative vs news/market sentiment
  compare_peers         — Multi-company comparison at configurable depth
  search_across_sources — Universal search across all indexes simultaneously
  track_over_time       — Chronological topic evolution across quarters

The MCP endpoint is available at: /mcp
"""

import json
from pathlib import Path
from typing import Optional

from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

from app.mcp_server.config import (
    ALL_INDEXES,
    S3_VECTOR_BUCKET,
    S3_VECTOR_BUCKET_BROKER,
    S3_VECTOR_BUCKET_NEWS,
    S3_VECTOR_BUCKET_PRESENTATION,
    S3_VECTOR_INDEX_BROKER,
    S3_VECTOR_INDEX_CHUNKS,
    S3_VECTOR_INDEX_NEWS,
    S3_VECTOR_INDEX_PRESENTATION,
    S3_VECTOR_INDEX_SUMMARIES,
    S3_VECTOR_INDEX_THEMES,
    S3_VECTOR_INDEX_WTT,
    S3_SOURCE_BUCKET,
    S3_SOURCE_PREFIX,
    S3_SOURCE_PREFIX_BROKER,
    S3_SOURCE_PREFIX_PPT,
)
from app.mcp_server.pg_client import (
    check_pg_health,
    query_index_prices_by_date,
    query_index_prices_by_ticker,
    query_stock_prices_by_date,
    query_stock_prices_by_ticker,
)
from app.mcp_server.pg_quant_client import (
    FACTOR_TABLE_MAP,
    check_pg_quant_health,
    query_factor_leaderboard,
    query_factor_scores,
    query_rebal_fundamentals,
    query_screen_stocks,
    query_shareholding_data,
    query_stock_eligibility,
)
from app.mcp_server.pg_market_client import (
    check_pg_market_health,
    query_index_constituents,
    query_liquidity_profile,
    query_stock_technicals,
    query_surveillance_status,
)
from app.mcp_server.pg_mf_client import (
    check_pg_mf_health,
    query_mf_holdings_by_fund,
    query_mf_holdings_by_stock,
    query_mf_nav,
    query_mf_universe,
)
from app.mcp_server.pg_news_client import query_news_themes
from app.mcp_server.s3v_client import (
    check_health,
    embed,
    get_s3_object,
    get_s3_text,
    list_s3_prefix,
    list_s3_runs,
    query_indexes,
)

mcp = FastMCP(
    "ConcallSearch",
    json_response=True,
    streamable_http_path="/",
    stateless_http=True,
    transport_security=TransportSecuritySettings(
        allowed_hosts=[
            "wm-ai-api-stag.smallcase.com",
            "wm-ai-api.util.smallcase.com",
            "localhost",
            "127.0.0.1",
        ],
    ),
)

# Skills directory — .md playbook files loaded by get_skill_playbook
_SKILLS_DIR = Path(__file__).parent / "skills"


def _build_filters(**kwargs: Optional[str]) -> dict[str, str]:
    """Build a metadata filter dict, dropping None and empty-string values."""
    return {k: v for k, v in kwargs.items() if v is not None and v != ""}


# Source-name → (index list, bucket) mapping used by filter_vectors
_SOURCE_MAP: dict[str, tuple[list[str], str]] = {
    "concall": (
        [S3_VECTOR_INDEX_CHUNKS, S3_VECTOR_INDEX_THEMES,
         S3_VECTOR_INDEX_SUMMARIES, S3_VECTOR_INDEX_WTT],
        S3_VECTOR_BUCKET,
    ),
    "ppt":    ([S3_VECTOR_INDEX_PRESENTATION], S3_VECTOR_BUCKET_PRESENTATION),
    "news":   ([S3_VECTOR_INDEX_NEWS],          S3_VECTOR_BUCKET_NEWS),
    "broker": ([S3_VECTOR_INDEX_BROKER],        S3_VECTOR_BUCKET_BROKER),
}

_NEUTRAL_VEC: list[float] | None = None


def _get_neutral_vec() -> list[float]:
    """Cached neutral embedding used as a placeholder vector in filter_vectors."""
    global _NEUTRAL_VEC
    if _NEUTRAL_VEC is None:
        _NEUTRAL_VEC = embed(["financial document"])[0]
    return _NEUTRAL_VEC


# ===========================================================================
# LAYER 0 — SYSTEM
# ===========================================================================


# ---------------------------------------------------------------------------
# Layer 0 — discover_data
# ---------------------------------------------------------------------------


@mcp.tool()
def discover_data(
    ticker: Optional[str] = None,
    source: Optional[str] = None,
) -> str:
    """Discover what tickers, quarters, and data types are indexed across all sources.

    Always call this first to confirm what data is available before querying
    with Layer 1 or Layer 2 tools. Avoids wasted calls on tickers/quarters
    that have no data.

    Args:
        ticker: Optional ticker to filter (e.g. "TATASTEEL"). If omitted, returns all.
        source: Optional data source filter: "concall" | "ppt" | "broker" | "news" | "all".
                Defaults to "concall" (most common). Use "all" for full discovery.

    Returns:
        JSON with available runs. Each run has ticker, quarter, fy, run_name.
        Also includes a summary of which sources have data per ticker when source="all".
    """
    source = (source or "concall").lower()

    # Concall runs (always available via S3 source bucket scan)
    concall_runs = list_s3_runs(ticker)

    if source == "concall":
        return json.dumps(concall_runs, indent=2)

    # For "all", attempt to discover PPT and broker data too
    result: dict = {"concall_runs": concall_runs}

    if source in ("ppt", "all"):
        try:
            prefix = f"{S3_SOURCE_PREFIX_PPT}/{ticker}/" if ticker else f"{S3_SOURCE_PREFIX_PPT}/"
            ppt_keys = list_s3_prefix(S3_SOURCE_BUCKET, prefix)
            ppt_tickers = list({k.split("/")[1] for k in ppt_keys if k.count("/") >= 2})
            result["ppt_available"] = sorted(set(ppt_tickers))
        except Exception as e:
            result["ppt_available"] = []
            result["ppt_index_error"] = str(e)

    if source in ("broker", "all"):
        try:
            disc_q = f"{ticker} broker analyst report" if ticker else "broker analyst recommendation"
            disc_filters = _build_filters(ticker=ticker, chunk_type="recommendation")
            recs = query_indexes(
                disc_q, [S3_VECTOR_INDEX_BROKER], disc_filters, 100,
                bucket_name=S3_VECTOR_BUCKET_BROKER,
            )
            broker_map: dict[str, dict] = {}
            for r in recs:
                t = r.get("ticker") or r.get("company_name", "unknown")
                p = r.get("period", "")
                b = r.get("broker_name", "")
                if t:
                    if t not in broker_map:
                        broker_map[t] = {"periods": set(), "brokers": set()}
                    if p:
                        broker_map[t]["periods"].add(p)
                    if b:
                        broker_map[t]["brokers"].add(b)
            result["broker_coverage"] = {
                t: {"periods": sorted(v["periods"]), "brokers": sorted(v["brokers"])}
                for t, v in sorted(broker_map.items())
            }
        except Exception as e:
            result["broker_coverage"] = {}
            result["broker_error"] = str(e)

    if source in ("news", "all"):
        # News has no structured "runs" to enumerate — summarise which concall tickers also have news
        news_tickers = sorted({r["ticker"] for r in concall_runs})
        result["news_tickers_with_concall_data"] = news_tickers
        result["news_note"] = "News data indexed for all tickers; use get_news_data to query"

    return json.dumps(result, indent=2)


# ---------------------------------------------------------------------------
# Layer 0 — get_skill_playbook
# ---------------------------------------------------------------------------


@mcp.tool()
def get_skill_playbook(
    skill_name: str,
) -> str:
    """Load the full playbook for a named skill.

    Skills are analyst workflow patterns. The system prompt lists skill names
    and 1-line descriptions. Call this tool when a skill is relevant to get
    the complete instructions: tool sequence, extraction rules, output format.

    Available skills:
      adaptive-sector-report — Dynamic sector report for emerging/thematic sectors
      broker-view          — Full broker consensus: ratings, TP range, catalysts, risks
      company-brief        — Full investment note on a single company
      company-profile      — PPT-first business profile: segments, geography, management
      conviction-check     — Multi-signal conviction: quant + narrative + WTT + technicals
      credibility-audit    — WTT delivery scorecard + behavioral patterns
      earnings-preview     — What to watch before upcoming results
      earnings-reaction    — Stock price reaction around earnings date (T-2 to T+5)
      entity-tracker       — Track a named project/product/segment across time
      financial-deep-dive  — Numbers-first analysis from PPT + broker data
      fund-view            — Fund profile: NAV performance, AUM, top holdings
      latest-update        — Recency-first snapshot across concall + news + broker
      narrative-divergence — Management vs market gap analysis
      peer-comparison      — Head-to-head 2-3 companies with verdict
      peer-quant-compare   — Side-by-side factor scores + technicals for 2-4 tickers
      price-context        — Point-in-time stock and index prices on a date
      price-momentum       — 52-week return vs benchmark, YTD performance
      quant-profile        — Full quant scorecard: factor scores, technicals, surveillance
      quick-lookup         — Simple factual queries, max 2 tools
      risk-radar           — Risk assessment with persistence tracking
      risk-screen          — Risk flags: surveillance + liquidity + quality + eligibility
      sector-report        — Comprehensive sector comparison (3+ companies)
      sector-scan          — Factor leaderboard: top/bottom stocks by factor within sector
      smart-money          — MF institutional ownership: which funds hold it and at what %

    Args:
        skill_name: Skill identifier (e.g. "credibility-audit").

    Returns:
        Full playbook text as a string. Follow it exactly.
    """
    skill_file = _SKILLS_DIR / f"{skill_name}.md"
    if not skill_file.exists():
        available = sorted(p.stem for p in _SKILLS_DIR.glob("*.md")) if _SKILLS_DIR.exists() else []
        return json.dumps({
            "error": f"Skill '{skill_name}' not found.",
            "available_skills": available,
        }, indent=2)
    return skill_file.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Layer 0 — health_check
# ---------------------------------------------------------------------------


@mcp.tool()
def health_check() -> str:
    """Check that the MCP server and all data source dependencies are healthy.

    Verifies OpenAI API key, AWS S3 Vector buckets (concall / PPT / news / broker),
    and PostgreSQL price database connectivity.

    Always call this first in an evaluation session or when tools return
    unexpected empty results.

    Returns:
        JSON with status ("ok" | "degraded" | "unhealthy"), message, and checks dict.
        status="ok"       — all sources healthy.
        status="degraded" — one source is down; other tools may still work.
        status="unhealthy"— core S3 Vector dependencies (OpenAI + AWS) are both down.
    """
    h = check_health()
    openai_ok = h["openai_configured"]
    aws_ok = h["aws_ok"]
    aws_error = h.get("aws_error")

    h_pg = check_pg_health()
    pg_configured = h_pg["pg_configured"]
    pg_ok = h_pg["pg_ok"]
    pg_error = h_pg.get("pg_error")

    h_pg_quant = check_pg_quant_health()
    pg_quant_ok = h_pg_quant["pg_quant_ok"]
    pg_quant_error = h_pg_quant.get("pg_quant_error")

    h_pg_market = check_pg_market_health()
    pg_market_ok = h_pg_market["pg_market_ok"]
    pg_market_error = h_pg_market.get("pg_market_error")

    h_pg_mf = check_pg_mf_health()
    pg_mf_ok = h_pg_mf["pg_mf_ok"]
    pg_mf_error = h_pg_mf.get("pg_mf_error")

    # Determine status: unhealthy only if core S3V deps (OpenAI + AWS) are both down.
    # PG failures are "degraded" — concall/news/PPT tools still work independently.
    if openai_ok and aws_ok and pg_ok and pg_quant_ok and pg_market_ok and pg_mf_ok:
        status = "ok"
        message = "All data sources healthy."
    elif not openai_ok and not aws_ok:
        status = "unhealthy"
        message = "OpenAI key is not set and AWS check failed. S3 Vector tools will not work."
    else:
        status = "degraded"
        parts = []
        if not openai_ok:
            parts.append("OpenAI key not set (search/embedding tools will fail)")
        if not aws_ok:
            parts.append(f"AWS check failed: {aws_error}")
        if pg_configured and not pg_ok:
            parts.append(f"PG price DB unreachable: {pg_error} (price tools will fail)")
        elif not pg_configured:
            parts.append("PG price DB not configured (price tools unavailable)")
        if not pg_quant_ok:
            parts.append(f"PG quant scores unreachable: {pg_quant_error} (factor score tools will fail)")
        if not pg_market_ok:
            parts.append(f"PG market structure unreachable: {pg_market_error} (technicals/surveillance/liquidity tools will fail)")
        if not pg_mf_ok:
            parts.append(f"PG mutual funds unreachable: {pg_mf_error} (MF tools will fail)")
        message = "; ".join(parts) + "."

    checks: dict = {
        "openai_configured": openai_ok,
        "aws_ok": aws_ok,
        "pg_configured": pg_configured,
        "pg_ok": pg_ok,
        "pg_quant_ok": pg_quant_ok,
        "pg_market_ok": pg_market_ok,
        "pg_mf_ok": pg_mf_ok,
    }
    if aws_error is not None:
        checks["aws_error"] = aws_error
    if pg_error is not None:
        checks["pg_error"] = pg_error
    if pg_quant_error is not None:
        checks["pg_quant_error"] = pg_quant_error
    if pg_market_error is not None:
        checks["pg_market_error"] = pg_market_error
    if pg_mf_error is not None:
        checks["pg_mf_error"] = pg_mf_error

    return json.dumps({"status": status, "message": message, "checks": checks}, indent=2)


# ===========================================================================
# LAYER 1 — DOMAIN DATA: S3 VECTOR (concall / PPT / news / broker)
# ===========================================================================


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — filter_vectors
# ---------------------------------------------------------------------------


@mcp.tool()
def filter_vectors(
    source: str,
    ticker: Optional[str] = None,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    doc_type: Optional[str] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    top_k: int = 200,
) -> str:
    """Metadata-only lookup across S3 vector indexes — no semantic ranking, like Ctrl+F.

    Use when you need all vectors matching metadata criteria rather than top-k
    semantically similar results. Scores are irrelevant and stripped from output.
    Results sorted newest-first: by date (news) or fy+quarter (concall/ppt/broker).

    source values:
      "concall" — all concall indexes (chunks, themes, summaries, wtt)
      "ppt"     — investor presentation slides, charts, tables
      "news"    — news article themes
      "broker"  — broker analyst reports
      "all"     — all four sources above

    Example use cases:
    - "All news for SOUTHBANK"         → source="news", ticker="SOUTHBANK"
    - "All WTT entries for DLF FY26"   → source="concall", doc_type="wtt_action",
                                          ticker="DLF", fy="FY26"
    - "Every Q3FY26 PPT slide for CENTURYPLY" → source="ppt", ticker="CENTURYPLY",
                                                 quarter="Q3", fy="FY26"

    Args:
        source: Data source. One of "concall", "ppt", "news", "broker", "all".
        ticker: Filter by company ticker (e.g. "SOUTHBANK").
        quarter: Filter by quarter (e.g. "Q3").
        fy: Filter by fiscal year (e.g. "FY26").
        doc_type: Filter by document type within the index (e.g. "wtt_action",
                  "pos_theme", "pres_table", "overall_summary").
        date_from: ISO date lower bound for news (e.g. "2026-01-01").
        date_to: ISO date upper bound for news (e.g. "2026-06-01").
        top_k: Max results per index. Default 200. Raise for exhaustive lookups.

    Returns:
        Single source: JSON with "source", "total", "results" array (score stripped).
        source="all": JSON with "total" and "by_source" dict (one key per source).
    """
    from concurrent.futures import ThreadPoolExecutor as _TPE
    from concurrent.futures import as_completed as _as_completed

    source_key = source.lower()
    valid = list(_SOURCE_MAP.keys())
    if source_key == "all":
        sources_to_query = valid
    elif source_key in _SOURCE_MAP:
        sources_to_query = [source_key]
    else:
        return json.dumps({
            "error": f"Unknown source '{source}'. Valid: {', '.join(valid + ['all'])}"
        })

    filters = _build_filters(ticker=ticker, quarter=quarter, fy=fy, doc_type=doc_type)

    if date_from or date_to:
        from datetime import datetime, timezone
        ts_range: dict = {}
        if date_from:
            ts_range["$gte"] = int(
                datetime.strptime(date_from, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()
            )
        if date_to:
            ts_range["$lte"] = int(
                datetime.strptime(date_to, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()
            )
        filters["date_ts"] = ts_range

    neutral_vec = _get_neutral_vec()

    def _fetch(src: str) -> tuple[str, list[dict]]:
        indexes, bucket = _SOURCE_MAP[src]
        results = query_indexes("", indexes, filters, top_k,
                                bucket_name=bucket, query_vec=neutral_vec)
        for r in results:
            r.pop("score", None)
        return src, results

    per_source: dict[str, list[dict]] = {}
    if len(sources_to_query) == 1:
        src, results = _fetch(sources_to_query[0])
        per_source[src] = results
    else:
        with _TPE(max_workers=len(sources_to_query)) as pool:
            futures = {pool.submit(_fetch, s): s for s in sources_to_query}
            for f in _as_completed(futures):
                src, results = f.result()
                per_source[src] = results

    def _sort(src: str, items: list[dict]) -> list[dict]:
        if src == "news":
            return sorted(items, key=lambda r: -(r.get("date_ts") or 0))
        return sorted(items,
                      key=lambda r: (r.get("fy", ""), r.get("quarter", "")),
                      reverse=True)

    if source_key != "all":
        src = sources_to_query[0]
        sorted_results = _sort(src, per_source[src])
        return json.dumps(
            {"source": src, "total": len(sorted_results), "results": sorted_results},
            indent=2,
        )

    by_source = {
        src: {"total": len(_sort(src, items)), "results": _sort(src, items)}
        for src, items in per_source.items()
    }
    return json.dumps(
        {"total": sum(v["total"] for v in by_source.values()), "by_source": by_source},
        indent=2,
    )


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_broker_data
# ---------------------------------------------------------------------------


@mcp.tool()
def get_broker_data(
    query: Optional[str] = None,
    ticker: Optional[str] = None,
    company_name: Optional[str] = None,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    broker_name: Optional[str] = None,
    rating: Optional[str] = None,
    chunk_type: Optional[str] = None,
    since_date: Optional[str] = None,
    top_k: int = 15,
) -> str:
    """Search broker/analyst reports for ratings, target prices, investment hypotheses,
    risk factors, catalysts, and page-level analysis.

    Two modes:

    RETRIEVAL MODE (no query): Returns full broker view for ticker+period.
      Fetches recommendation chunks (one per broker), computes a consensus block
      (ratings distribution, avg/min/max TP), then fetches catalysts and risk factors.
      Use when you want the complete broker picture: "get all broker data for CENTURYPLY Q3FY26".

    SEARCH MODE (query provided): Semantic search across broker report chunks.
      Use when looking for specific content: "MDF expansion catalyst" or "raw material risk".

    chunk_type filter options:
      "recommendation" — one per broker per period; rating, target_price, CMP,
                         investment_hypothesis, price_movement_potential.
      "risk_factor"    — individual risk items extracted per broker.
      "catalyst"       — individual catalyst items extracted per broker.
      "page_summary"   — per-page LLM summaries from the report.

    Filterable: ticker, company_name, quarter, fy, broker_name, rating, chunk_type.

    IMPORTANT — ticker vs company_name:
      The ticker stored in vector metadata is extracted from the broker PDF and may
      differ from the canonical NSE ticker (e.g. a broker may write "AERIND" for
      Aeroflex Industries instead of "AEROFLEX"). If a ticker lookup returns no
      results, retry using company_name (e.g. company_name="Aeroflex Industries").
      company_name is the full company name as written in the broker report and is
      more consistent across brokers than the ticker field.

    Args:
        query: Semantic search query. Omit for retrieval mode.
        ticker: Company ticker as stored in broker report (e.g. "CENTURYPLY").
                May differ from canonical NSE ticker — use company_name as fallback.
        company_name: Full company name (e.g. "Aeroflex Industries"). Use when
                      ticker lookup returns no results or ticker is uncertain.
        quarter: Quarter filter (e.g. "Q3").
        fy: Fiscal year filter (e.g. "FY26").
        broker_name: Full broker name filter (e.g. "ICICI Securities").
        rating: Rating filter: "Buy" | "Sell" | "Hold" | "Neutral".
        chunk_type: Chunk type filter (recommendation | risk_factor | catalyst | page_summary).
        since_date: ISO date (YYYY-MM-DD). Filters to reports published on or after this date
                    using server-side date_of_recommendation_ts range filter. Use for "latest
                    broker view" queries without a specific quarter.
        top_k: Max results. Default 15.

    Returns:
        SEARCH MODE: JSON array of broker report chunks with score, text,
                     broker_name, ticker, company_name, rating, target_price, chunk_type.
        RETRIEVAL MODE: JSON with brokers (per-broker recommendation details),
                        consensus (ratings count, avg/range TP),
                        catalysts, and risk_factors lists.
    """
    # since_date is applied as client-side post-filter on the string field
    # date_of_recommendation (e.g. "2026-02-09"). The broker index does not
    # store a numeric timestamp variant, so server-side range filters on it
    # return zero results.

    # SEARCH MODE
    if query:
        filters = _build_filters(
            ticker=ticker, company_name=company_name, quarter=quarter, fy=fy,
            broker_name=broker_name, rating=rating, chunk_type=chunk_type,
        )
        try:
            results = query_indexes(
                query, [S3_VECTOR_INDEX_BROKER], filters, top_k,
                bucket_name=S3_VECTOR_BUCKET_BROKER,
            )
            if since_date:
                results = [r for r in results
                           if r.get("date_of_recommendation", "") >= since_date]
            return json.dumps(results, indent=2)
        except Exception as e:
            return json.dumps({"error": str(e), "results": []}, indent=2)

    # RETRIEVAL MODE — fetch recommendations, catalysts, risk factors in parallel
    from concurrent.futures import ThreadPoolExecutor

    # Fetch a larger batch when since_date is set so post-filtering has enough candidates
    fetch_k = max(top_k, 50) if since_date else top_k

    disc_q = f"{ticker or company_name} broker analyst report" if (ticker or company_name) else "broker analyst recommendation"
    rec_filters = _build_filters(
        ticker=ticker, company_name=company_name, quarter=quarter, fy=fy,
        broker_name=broker_name, chunk_type="recommendation",
    )
    cat_filters = _build_filters(
        ticker=ticker, company_name=company_name, quarter=quarter, fy=fy,
        broker_name=broker_name, chunk_type="catalyst",
    )
    risk_filters = _build_filters(
        ticker=ticker, company_name=company_name, quarter=quarter, fy=fy,
        broker_name=broker_name, chunk_type="risk_factor",
    )

    def _fetch(filters: dict, limit: int) -> list:
        try:
            return query_indexes(disc_q, [S3_VECTOR_INDEX_BROKER], filters, limit,
                                 bucket_name=S3_VECTOR_BUCKET_BROKER)
        except Exception:
            return []

    with ThreadPoolExecutor(max_workers=3) as pool:
        f_recs  = pool.submit(_fetch, rec_filters,  fetch_k)
        f_cats  = pool.submit(_fetch, cat_filters,  fetch_k)
        f_risks = pool.submit(_fetch, risk_filters, fetch_k)
        recs  = f_recs.result()
        cats  = f_cats.result()
        risks = f_risks.result()

    # Client-side date filter on the string field date_of_recommendation
    if since_date:
        recs  = [r for r in recs  if r.get("date_of_recommendation", "") >= since_date]
        cats  = [r for r in cats  if r.get("date_of_recommendation", "") >= since_date]
        risks = [r for r in risks if r.get("date_of_recommendation", "") >= since_date]
        # Re-apply top_k after filtering
        recs  = recs[:top_k]
        cats  = cats[:top_k]
        risks = risks[:top_k]

    # Build consensus block from recommendation chunks
    consensus: dict = {}
    if recs:
        tps = [r["target_price"] for r in recs
               if isinstance(r.get("target_price"), (int, float))]
        ratings = [r["rating"] for r in recs if r.get("rating")]
        brokers = sorted({r["broker_name"] for r in recs if r.get("broker_name")})
        rating_counts: dict[str, int] = {}
        for rt in ratings:
            rating_counts[rt] = rating_counts.get(rt, 0) + 1
        consensus = {
            "broker_count": len(brokers),
            "brokers": brokers,
            "ratings": rating_counts,
        }
        if tps:
            consensus["avg_target_price"] = round(sum(tps) / len(tps), 0)
            consensus["tp_range"] = [min(tps), max(tps)]

    return json.dumps({
        "brokers": recs,
        "consensus": consensus,
        "catalysts": cats,
        "risk_factors": risks,
    }, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_broker_themes
# ---------------------------------------------------------------------------

# Raw page_text field per theme — large (full OCR'd page text + structured
# tables). Useful occasionally but token-heavy, so stripped unless requested.
_BROKER_THEME_HEAVY_FIELD = "page_text"


@mcp.tool()
def get_broker_themes(
    query: Optional[str] = None,
    ticker: Optional[str] = None,
    company_name: Optional[str] = None,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    period: Optional[str] = None,
    broker_name: Optional[str] = None,
    theme_name: Optional[str] = None,
    include_page_text: bool = False,
    top_k: int = 15,
) -> str:
    """Fetch synthesized analyst THEME vectors from broker reports.

    Themes are a distinct, richer layer in the wm-brokers index (chunk_type="theme"),
    separate from the recommendation/risk_factor/catalyst/page_summary chunks served by
    get_broker_data. Each theme is an analyst-written thematic synthesis of one report
    section — e.g. "Concall highlights and ECD growth drivers", "Estimates revision and
    valuation", "Key operational highlights and strategic initiatives" — and carries
    forward-looking sensitivities, multi-year financial series, and the thesis the broker
    is underwriting. Use this for the qualitative growth/risk/valuation read that broker
    consensus numbers alone don't convey.

    Two modes:

    RETRIEVAL MODE (no query): Returns all themes for a ticker/company at a given period.
      Use to load the full thematic view: "all broker themes for VGUARD Q4FY26".

    SEARCH MODE (query provided): Semantic search across theme chunks for a specific
      angle: "rural demand drivers", "margin sensitivity", "premiumization runway".

    Both modes always pin chunk_type="theme".

    Key fields returned per theme:
      theme_name            — the analyst's section/theme label.
      text                  — the thematic synthesis (incl. forward sensitivities / thesis).
      concept_keywords      — comma-separated concept tags (e.g. "EBITDA_margin,premiumization").
      numeric_highlights    — comma-separated key figures (CAGRs, TP, financial series).
      analyst_names         — report authors.
      investment_hypothesis — the broker's underlying thesis (when populated).
      broker_name, rating, target_price, previous_target_price,
      price_movement_potential, period, quarter, fy, company_name, ticker,
      date_of_recommendation.

    IMPORTANT — ticker vs company_name:
      The ticker stored in broker vector metadata is extracted from the PDF and may
      differ from the canonical NSE ticker. If a ticker lookup returns no results,
      retry with company_name (the full name as written in the report is more consistent).

    Args:
        query: Semantic search query. Omit for retrieval mode.
        ticker: Company ticker as stored in broker report (e.g. "CROMPTON").
        company_name: Full company name fallback (e.g. "V-Guard Industries").
        quarter: Quarter filter (e.g. "Q4").
        fy: Fiscal year filter (e.g. "FY26").
        period: Combined period filter (e.g. "Q4FY26") — preferred for the broker index.
        broker_name: Broker filter (e.g. "Centrum Broking").
        theme_name: Exact theme-name filter (use a value seen in a prior result).
        include_page_text: If True, keep the large raw page_text field. Default False
                           (stripped to save tokens).
        top_k: Max results. Default 15.

    Returns:
        JSON array of theme chunks, each with score, theme_name, text, concept_keywords,
        numeric_highlights, analyst_names, broker_name, rating, target_price, period, etc.
        Returns {"error": ..., "themes": []} on failure.
    """
    filters = _build_filters(
        ticker=ticker, company_name=company_name, quarter=quarter, fy=fy,
        period=period, broker_name=broker_name, theme_name=theme_name,
        chunk_type="theme",
    )

    # In retrieval mode use a broad discovery query so the ANN search returns a
    # representative spread of the ticker's themes (server-side filters do the narrowing).
    search_text = query or (
        f"{ticker or company_name} analyst themes growth margins valuation outlook risks"
        if (ticker or company_name) else "broker analyst theme growth margins valuation"
    )

    try:
        results = query_indexes(
            search_text, [S3_VECTOR_INDEX_BROKER], filters, top_k,
            bucket_name=S3_VECTOR_BUCKET_BROKER,
        )
    except Exception as e:
        return json.dumps({"error": str(e), "themes": []}, indent=2)

    if not include_page_text:
        for r in results:
            r.pop(_BROKER_THEME_HEAVY_FIELD, None)

    return json.dumps(results, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_credibility_data
# ---------------------------------------------------------------------------


@mcp.tool()
def get_credibility_data(
    ticker: str,
    query: Optional[str] = None,
    fy: Optional[str] = None,
    content: Optional[list[str]] = None,
    content_tag: Optional[str] = None,
    top_k: int = 20,
) -> str:
    """Access Walk-The-Talk credibility data for a company.

    Single gateway to the concall-wtt index. Supports two modes:

    Full report mode (no query): Returns all requested content facets.
    Verify mode (query provided): Searches for a specific named commitment.

    content options:
      "scorecard"    — delivery_rate + met/missed lists (cv_met + cv_missed).
      "patterns"     — behavioral patterns with consistency_score (cv_theme).
      "narrative"    — credibility narrative chunks (cv_overall_chunk).
      "commitments"  — WTT-tracked commitments with deviation_assessment (wtt_action).

    Set top_k=50 for comprehensive audits (DLF has ~25 tracked commitments).
    Use content_tag to filter by WTT topic (e.g. "Debt Reduction", "New Launches").

    The deviation_assessment field is the primary credibility signal — always read it
    verbatim. It explains exactly how a commitment deviated from what was promised.

    Args:
        ticker: Stock ticker (e.g. "DLF").
        query: Optional commitment to verify (e.g. "Dahlias launch timeline").
               When provided → verify mode: searches wtt_action docs.
               When omitted → full report mode: returns requested content facets.
        fy: Optional fiscal year scope (e.g. "FY26").
        content: List of facets to return. Default: ["scorecard","patterns","narrative"].
        content_tag: WTT topic tag filter (e.g. "Capital Expenditure", "Debt Reduction").
        top_k: Results per facet. Default 20. Use 50 for comprehensive audits.

    Returns:
        JSON with requested facets. Scorecard includes delivery_rate.
        All WTT results include deviation_assessment where available.
    """
    if content is None:
        content = ["scorecard", "patterns", "narrative"]

    result: dict = {"ticker": ticker}
    if fy:
        result["fy"] = fy

    # Verify mode: query provided → search for specific commitment
    if query:
        commit_filters = _build_filters(
            ticker=ticker, fy=fy, doc_type="wtt_action", content_tag=content_tag,
        )
        commitments = query_indexes(query, [S3_VECTOR_INDEX_WTT], commit_filters, top_k)
        result["mode"] = "verify"
        result["query"] = query
        result["commitments"] = commitments
        return json.dumps(result, indent=2)

    # Full report mode
    result["mode"] = "full_report"

    if "scorecard" in content:
        half_k = max(top_k // 2, 5)
        scorecard_base = _build_filters(ticker=ticker, fy=fy, content_tag=content_tag)
        met = query_indexes(
            "commitment delivery met achieved",
            [S3_VECTOR_INDEX_WTT], {**scorecard_base, "doc_type": "cv_met"}, half_k
        )
        missed = query_indexes(
            "commitment delivery missed failed",
            [S3_VECTOR_INDEX_WTT], {**scorecard_base, "doc_type": "cv_missed"}, half_k
        )
        total = len(met) + len(missed)
        result["scorecard"] = {
            "total_tracked": total,
            "met_count": len(met),
            "missed_count": len(missed),
            "delivery_rate": round(len(met) / total, 2) if total > 0 else None,
        }
        result["commitments_met"] = met
        result["commitments_missed"] = missed

    if "patterns" in content:
        pattern_filters = _build_filters(ticker=ticker, fy=fy, doc_type="cv_theme")
        result["behavioral_patterns"] = query_indexes(
            "management behavioral patterns communication credibility",
            [S3_VECTOR_INDEX_WTT], pattern_filters, top_k
        )

    if "narrative" in content:
        narrative_filters = _build_filters(ticker=ticker, fy=fy, doc_type="cv_overall_chunk")
        result["credibility_narrative"] = query_indexes(
            "management credibility overall assessment",
            [S3_VECTOR_INDEX_WTT], narrative_filters, top_k
        )

    if "commitments" in content:
        commit_filters = _build_filters(
            ticker=ticker, fy=fy, doc_type="wtt_action", content_tag=content_tag,
        )
        result["wtt_commitments"] = query_indexes(
            "management commitments forward guidance planned actions",
            [S3_VECTOR_INDEX_WTT], commit_filters, top_k
        )

    return json.dumps(result, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_earnings_data
# ---------------------------------------------------------------------------


@mcp.tool()
def get_earnings_data(
    ticker: str,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    query: Optional[str] = None,
    content: Optional[list[str]] = None,
    tag: Optional[str] = None,
    sentiment: Optional[str] = None,
    doc_type: Optional[str] = None,
    theme_name: Optional[str] = None,
    keywords: Optional[str] = None,
    page: Optional[str] = None,
    since_date: Optional[str] = None,
    top_k: int = 10,
) -> str:
    """Access earnings call data — summaries, themes, and transcripts.

    Single gateway to all three concall indexes (concall-chunks, concall-themes,
    concall-summaries). Replaces 10 separate tools.

    Two modes controlled by the query parameter:

    Retrieval mode (no query): Fetches known documents by ticker+quarter+fy.
    Use the content list to control which facets to return. One query_indexes
    call per content type — batch everything in one call.

    Search mode (query provided): Semantic search across relevant indexes.
    The content parameter is ignored; filters (tag, sentiment, doc_type,
    theme_name, keywords, page) narrow the search results.

    content options (retrieval mode):
      "summary"              — full narrative summary (concall-summaries).
      "themes_positive"      — positive themes with child_count.
      "themes_negative"      — negative themes with child_count.
      "themes_analyst"       — analyst Q&A cluster themes.
      "evidence"             — verbatim supporting chunks (concall-chunks).
                               Adds evidence for any sentiment requested.
      "actions_planned"      — forward commitments (doc_type=plan chunks).
      "actions_executed"     — execution claims (doc_type=exec chunks).
      "sentiment_distribution" — sentiment counts + top pos/neg quotes.

    Metadata keyword filters (search mode):
      theme_name: exact match on theme name field.
      keywords:   exact match on keywords field (descriptive tags, NOT entity names).
      page:       exact match on PDF page number.

    NOTE: keywords field stores descriptive tags (e.g. "unit size, floor height"),
    NOT entity names. Use semantic query for entity cross-referencing instead.

    Args:
        ticker: Stock ticker (e.g. "TATASTEEL").
        quarter: Quarter (e.g. "Q3"). Required for retrieval mode.
        fy: Fiscal year (e.g. "FY26"). Required for retrieval mode.
        query: Semantic search query. Activates search mode when provided.
        content: Facets to return in retrieval mode. Default: ["summary"].
        tag: E (executed) / P (planned) / N (neutral) filter (search mode).
        sentiment: positive / negative / neutral filter (search mode).
        doc_type: Override doc_type filter (search mode).
        theme_name: Exact theme name filter (cross-referencing).
        keywords: Exact keywords field filter (descriptive tags only).
        page: PDF page number filter (stringified int, e.g. "12").
        since_date: ISO date (YYYY-MM-DD). Filters to calls broadcast on or after this date
                    using server-side broadcast_date_ts range filter. Use for "latest" queries
                    without a specific quarter — e.g. since_date="2025-10-01" for Q3FY26+.
        top_k: Results per facet or search. Default 10; use 30+ for comprehensive coverage.

    Returns:
        JSON with requested facets in retrieval mode, or search results in search mode.
    """
    if content is None:
        content = ["summary"]

    # Build server-side date range filter if since_date provided
    date_ts_filter: dict = {}
    if since_date:
        from datetime import datetime, timezone
        date_ts_filter["broadcast_date_ts"] = {
            "$gte": int(datetime.strptime(since_date, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())
        }

    # Search mode
    if query:
        search_filters = _build_filters(
            ticker=ticker, quarter=quarter, fy=fy,
            tag=tag, sentiment=sentiment, doc_type=doc_type,
            theme_name=theme_name, keywords=keywords, page=page,
        )
        search_filters.update(date_ts_filter)
        # Determine target indexes based on doc_type hint
        if doc_type in ("overall_summary",):
            indexes = [S3_VECTOR_INDEX_SUMMARIES]
        elif doc_type in ("pos_theme", "neg_theme", "cluster"):
            indexes = [S3_VECTOR_INDEX_THEMES]
        elif doc_type in ("child", "plan", "exec"):
            indexes = [S3_VECTOR_INDEX_CHUNKS]
        else:
            indexes = ALL_INDEXES
        results = query_indexes(query, indexes, search_filters, top_k)
        return json.dumps({"mode": "search", "query": query, "results": results}, indent=2)

    # Retrieval mode
    result: dict = {
        "ticker": ticker,
        "period": f"{quarter}{fy}" if quarter and fy else None,
        "mode": "retrieval",
    }

    def _filters(**kwargs):
        f = _build_filters(**kwargs)
        f.update(date_ts_filter)
        return f

    if "summary" in content:
        summary_filters = _filters(ticker=ticker, quarter=quarter, fy=fy,
                                   doc_type="overall_summary")
        q = f"{ticker} {quarter}{fy} overall earnings summary narrative"
        result["summary"] = query_indexes(q, [S3_VECTOR_INDEX_SUMMARIES], summary_filters, top_k=3)

    if "themes_positive" in content:
        pos_filters = _filters(ticker=ticker, quarter=quarter, fy=fy,
                               doc_type="pos_theme", theme_name=theme_name)
        q = f"{ticker} {quarter}{fy} positive themes opportunities growth"
        result["themes_positive"] = query_indexes(q, [S3_VECTOR_INDEX_THEMES], pos_filters, top_k=20)

    if "themes_negative" in content:
        neg_filters = _filters(ticker=ticker, quarter=quarter, fy=fy,
                               doc_type="neg_theme", theme_name=theme_name)
        q = f"{ticker} {quarter}{fy} negative themes risks headwinds challenges"
        result["themes_negative"] = query_indexes(q, [S3_VECTOR_INDEX_THEMES], neg_filters, top_k=20)

    if "themes_analyst" in content:
        analyst_filters = _filters(ticker=ticker, quarter=quarter, fy=fy,
                                   doc_type="cluster", theme_name=theme_name)
        q = f"{ticker} {quarter}{fy} analyst questions investor discussion Q&A"
        result["themes_analyst"] = query_indexes(q, [S3_VECTOR_INDEX_THEMES], analyst_filters, top_k=10)

    if "evidence" in content:
        sentiment_val = None
        if "themes_positive" in content and "themes_negative" not in content:
            sentiment_val = "positive"
        elif "themes_negative" in content and "themes_positive" not in content:
            sentiment_val = "negative"
        ev_filters = _filters(ticker=ticker, quarter=quarter, fy=fy,
                              doc_type="child", sentiment=sentiment_val, page=page)
        q = f"{ticker} {quarter}{fy} management statements evidence"
        result["evidence"] = query_indexes(q, [S3_VECTOR_INDEX_CHUNKS], ev_filters, top_k)

    if "actions_planned" in content:
        plan_filters = _filters(ticker=ticker, quarter=quarter, fy=fy, doc_type="plan")
        q = f"{ticker} {quarter}{fy} forward guidance commitments targets planned"
        result["actions_planned"] = query_indexes(q, [S3_VECTOR_INDEX_CHUNKS], plan_filters, top_k)

    if "actions_executed" in content:
        exec_filters = _filters(ticker=ticker, quarter=quarter, fy=fy, doc_type="exec")
        q = f"{ticker} {quarter}{fy} executed achieved delivered completed"
        result["actions_executed"] = query_indexes(q, [S3_VECTOR_INDEX_CHUNKS], exec_filters, top_k)

    if "sentiment_distribution" in content:
        chunk_filters = _filters(ticker=ticker, quarter=quarter, fy=fy, doc_type="child")
        q = f"{ticker} {quarter}{fy} financial performance results outlook"
        chunks = query_indexes(q, [S3_VECTOR_INDEX_CHUNKS], chunk_filters, top_k=80)
        pos_chunks = [c for c in chunks if c.get("sentiment") == "positive"]
        neg_chunks = [c for c in chunks if c.get("sentiment") == "negative"]
        neu_chunks = [c for c in chunks if c.get("sentiment") == "neutral"]
        result["sentiment_distribution"] = {
            "distribution": {
                "positive": len(pos_chunks),
                "negative": len(neg_chunks),
                "neutral": len(neu_chunks),
            },
            "top_positive": pos_chunks[:5],
            "top_negative": neg_chunks[:5],
        }

    return json.dumps(result, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_news_data
# ---------------------------------------------------------------------------


@mcp.tool()
def get_news_data(
    query: str = "",
    ticker: Optional[str] = None,
    tickers: Optional[list[str]] = None,
    date_from: Optional[str] = None,
    date_to: Optional[str] = None,
    compute_trend: bool = False,
    theme_name: Optional[str] = None,
    date: Optional[str] = None,
    top_k: int = 20,
    mode: str = "search",
) -> str:
    """Access news article themes for one or more companies.

    Two modes — choose based on the type of query:

    mode="filter" (DEFAULT for recency/date-range queries — queries PostgreSQL directly):
        Use when the question is time-based or ticker-based with no semantic intent:
        "latest news for DLF", "all DLF news in the last month", "news since date X".
        Pass ticker + date_from/date_to. No query embedding — fast SQL on news_themes table.
        Results ordered newest-first. query param is ignored in this mode.

    mode="search" (for semantic/topic queries — queries S3 Vector index):
        Use when the question requires semantic matching: "criminal case against DLF",
        "news about debt concerns", "negative sentiment around luxury launches".
        Requires a meaningful query string for embedding.
        Single ticker search: pass ticker (replaces search_news_themes).
        Trend analysis: pass compute_trend=True + date_from/date_to for trajectory.
        Cross-ticker: pass tickers=[list] to classify shared vs company-specific themes.

    Metadata filters (both modes):
      theme_name: substring match on news theme name.
      date:       exact date filter (YYYY-MM-DD, search mode only).

    Args:
        query: Semantic search query. Required for mode="search"; ignored for mode="filter".
        ticker: Single company ticker filter.
        tickers: Multi-company list (search mode: shared vs company-specific classification).
        date_from: ISO date lower bound (e.g. "2026-01-15").
        date_to: ISO date upper bound.
        compute_trend: When True (search mode only), adds trajectory and sentiment_summary.
        theme_name: Theme name filter (substring match).
        date: Exact publication date filter (YYYY-MM-DD, search mode only).
        top_k: Results. Default 20.
        mode: "filter" for SQL/recency queries (PostgreSQL); "search" for semantic queries (S3 Vector).

    Returns:
        JSON array of news results with theme_name, theme_details, positive/negative/neutral
        sentiment scores (0-1), date, ticker, company_name, ric.
        mode="search" with compute_trend=True: adds sentiment_summary and trajectory.
        mode="search" with tickers list: returns per_ticker_results + shared/company_specific themes.
    """
    if mode == "filter":
        results = query_news_themes(
            ticker=ticker,
            tickers=list(tickers) if tickers else None,
            date_from=date_from,
            date_to=date_to,
            theme_name=theme_name,
            limit=top_k,
        )
        return json.dumps(results, indent=2)
    if compute_trend and top_k < 20:
        top_k = 20

    # Cross-ticker mode
    if tickers:
        tickers_upper = [t.upper() for t in tickers]
        per_ticker: dict[str, list] = {}
        theme_ticker_map: dict[str, list[str]] = {}

        for t in tickers_upper:
            t_filters = _build_filters(ticker=t, theme_name=theme_name, date=date)
            results = query_indexes(query, [S3_VECTOR_INDEX_NEWS], t_filters,
                                    top_k, bucket_name=S3_VECTOR_BUCKET_NEWS)
            per_ticker[t] = results
            for r in results:
                tn = r.get("theme_name", "")
                if tn:
                    theme_ticker_map.setdefault(tn, [])
                    if t not in theme_ticker_map[tn]:
                        theme_ticker_map[tn].append(t)

        shared = sorted(
            [{"theme_name": tn, "tickers": tks}
             for tn, tks in theme_ticker_map.items() if len(tks) >= 2],
            key=lambda x: -len(x["tickers"]),
        )
        specific = sorted(
            [{"theme_name": tn, "ticker": tks[0]}
             for tn, tks in theme_ticker_map.items() if len(tks) == 1],
            key=lambda x: x["ticker"],
        )
        return json.dumps({
            "per_ticker_results": per_ticker,
            "shared_themes": shared,
            "company_specific_themes": specific,
        }, indent=2)

    # Single ticker or no ticker
    filters = _build_filters(ticker=ticker, theme_name=theme_name, date=date)

    # Server-side date range filtering via numeric timestamp fields
    if date_from or date_to:
        ts_range: dict = {}
        if date_from:
            from datetime import datetime, timezone
            ts_range["$gte"] = int(datetime.strptime(date_from, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())
        if date_to:
            from datetime import datetime, timezone
            ts_range["$lte"] = int(datetime.strptime(date_to, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())
        filters["date_ts"] = ts_range

    results = query_indexes(query, [S3_VECTOR_INDEX_NEWS], filters,
                            top_k, bucket_name=S3_VECTOR_BUCKET_NEWS)

    if not compute_trend:
        return json.dumps(results, indent=2)

    # Trend computation
    if results:
        sorted_results = sorted(results, key=lambda r: r.get("date", ""), reverse=False)

        if sorted_results:
            avg_pos = round(sum(r.get("positive", 0) for r in sorted_results) / len(sorted_results), 3)
            avg_neg = round(sum(r.get("negative", 0) for r in sorted_results) / len(sorted_results), 3)

            # Trajectory: compare first half to second half
            mid = len(sorted_results) // 2
            early = sorted_results[:mid] or sorted_results
            recent = sorted_results[mid:] or sorted_results
            early_neg = sum(r.get("negative", 0) for r in early) / len(early)
            recent_neg = sum(r.get("negative", 0) for r in recent) / len(recent)
            diff = recent_neg - early_neg
            if diff > 0.05:
                trajectory = "deteriorating"
            elif diff < -0.05:
                trajectory = "improving"
            else:
                trajectory = "stable"
        else:
            avg_pos, avg_neg, trajectory = 0.0, 0.0, "stable"
            sorted_results = []

        return json.dumps({
            "sentiment_summary": {
                "avg_positive": avg_pos,
                "avg_negative": avg_neg,
                "trajectory": trajectory,
                "count": len(sorted_results),
                "date_range": {
                    "from": sorted_results[0].get("date") if sorted_results else None,
                    "to": sorted_results[-1].get("date") if sorted_results else None,
                },
            },
            "themes": sorted_results,
        }, indent=2)

    return json.dumps({"sentiment_summary": {"count": 0}, "themes": []}, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_presentation_data
# ---------------------------------------------------------------------------


@mcp.tool()
def get_presentation_data(
    query: str,
    ticker: Optional[str] = None,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    slide_type: Optional[str] = None,
    doc_type: Optional[str] = None,
    page: Optional[str] = None,
    chart_type: Optional[str] = None,
    headings: Optional[str] = None,
    include_call_summary: bool = False,
    top_k: int = 10,
) -> str:
    """Search investor presentation slides, charts, and tables.

    Single gateway to the ppt-summaries index. Replaces search_presentation_slides
    and get_financial_snapshot (2 tools → 1).

    For entity cross-referencing: use semantic query (e.g. query="Dahlias financial
    metrics") — this reliably finds the entity within PPT table data. The headings
    field stores the FULL heading string (e.g. "Projects Summary [as on 31.12.2025]
    > All figures in Rs crore") and uses exact equality match, so it's only useful
    when you already know the exact stored heading from a prior search result.

    slide_type options: financial_data, operating_metrics, pipeline_launches,
    strategic_overview, corporate_structure, cover_admin.
    doc_type: not reliably populated in the index — do not filter by this. Use slide_type instead.

    Args:
        query: Semantic search query.
        ticker: Optional ticker filter.
        quarter: Optional quarter filter.
        fy: Optional fiscal year filter.
        slide_type: Filter by slide category.
        doc_type: Deprecated — not reliably populated. Pass None; use slide_type instead.
        page: Exact page number filter (stringified int, e.g. "12").
        chart_type: Filter by chart type (e.g. "bar", "line").
        headings: Exact heading path filter — primary entity cross-reference filter.
        include_call_summary: When True, also fetches the concall narrative summary
                              (replaces get_financial_snapshot behaviour).
        top_k: Results to return.

    Returns:
        JSON with ppt_results (slides/charts/tables) and optionally call_summary.
        Each PPT result includes text, slide_type, doc_type, page, chart_type, headings.
    """
    filters = _build_filters(
        ticker=ticker, quarter=quarter, fy=fy,
        slide_type=slide_type, doc_type=doc_type,
        page=page, chart_type=chart_type, headings=headings,
    )
    ppt_results = query_indexes(
        query, [S3_VECTOR_INDEX_PRESENTATION], filters, top_k,
        bucket_name=S3_VECTOR_BUCKET_PRESENTATION,
    )
    for r in ppt_results:
        if isinstance(r.get("tables"), str):
            try:
                r["tables"] = json.loads(r["tables"])
            except (json.JSONDecodeError, ValueError):
                pass

    if not include_call_summary:
        return json.dumps(ppt_results, indent=2)

    # include_call_summary: also fetch the concall narrative summary
    call_filters = _build_filters(
        ticker=ticker, quarter=quarter, fy=fy, doc_type="overall_summary",
    )
    call_summary = query_indexes(query, [S3_VECTOR_INDEX_SUMMARIES], call_filters, top_k=1)

    return json.dumps({
        "ppt_results": ppt_results,
        "call_summary": call_summary[0] if call_summary else None,
    }, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 Vector — get_raw_document
# ---------------------------------------------------------------------------


@mcp.tool()
def get_raw_document(
    ticker: str,
    quarter: str,
    fy: str,
    source: str,
    section: Optional[str] = None,
) -> str:
    """Fetch a complete raw JSON document from S3 storage (not vector search).

    Returns the FULL structured data without top_k limits or semantic ranking.
    Use this for deep analysis requiring complete data: all themes, all chunks,
    all WTT entries, exact financial tables.

    Pattern B — Full Context Loading: Call this first in a credibility audit or
    financial deep-dive to load the complete dataset, then use Layer 1/2 tools
    for targeted cross-referencing of specific entities found in the raw data.

    source options:
      "ppt"     — investor presentation JSON from wm-qtrly-ppt bucket.
                  Contains structured tables (headers + rows), slide summaries,
                  charts. Use for exact financial metrics.
      "broker"  — broker report JSON from wm-broker-report bucket.
                  Contains investment hypothesis, risk_factors, catalysts,
                  financial estimates. Returns all broker reports for this
                  ticker/period as a list (one entry per broker).
      "concall" — wm-aiConcall processing output from wm-concall bucket.
                  Contains all themes, all chunks, full WTT analysis.
                  No top_k limit — complete dataset for this company-quarter.

    section: Optional filter to extract a sub-section. For PPT: "tables",
             "financial_data", or a page number string like "page 3".
             For concall: "themes", "chunks", "wtt".

    Args:
        ticker: Stock ticker (e.g. "DLF").
        quarter: Quarter (e.g. "Q3").
        fy: Fiscal year (e.g. "FY26").
        source: "ppt" | "broker" | "concall".
        section: Optional section filter within the document.

    Returns:
        JSON document (or sub-section). Large response — process for entities
        and claims, then cross-reference with Layer 1 tools.
    """
    ticker_upper = ticker.upper()

    if source == "concall":
        # Find the matching run
        runs = list_s3_runs(ticker_upper)
        matching = [r for r in runs if r["quarter"] == quarter and r["fy"] == fy]
        if not matching:
            return json.dumps({
                "error": f"No concall run found for {ticker_upper} {quarter}{fy}",
                "available_quarters": [f"{r['quarter']}{r['fy']}" for r in runs],
            }, indent=2)

        run_name = matching[0]["run_name"]
        key = f"{S3_SOURCE_PREFIX}/{ticker_upper}/Main_{run_name}.json"
        try:
            doc = get_s3_object(S3_SOURCE_BUCKET, key)
            if doc is None:
                return json.dumps({"error": f"File not found: {key}"}, indent=2)

            if section:
                section_lower = section.lower()
                # Filter to relevant sub-section
                if section_lower in ("themes",):
                    filtered = {k: v for k, v in doc.items()
                                if any(x in k.lower() for x in ("theme", "pos", "neg", "cluster"))}
                    return json.dumps(filtered, indent=2)
                elif section_lower in ("chunks", "actions"):
                    filtered = {k: v for k, v in doc.items()
                                if any(x in k.lower() for x in ("chunk", "plan", "exec"))}
                    return json.dumps(filtered, indent=2)
                elif section_lower in ("wtt", "credibility"):
                    filtered = {k: v for k, v in doc.items()
                                if any(x in k.lower() for x in ("wtt", "cv_", "credib"))}
                    return json.dumps(filtered, indent=2)

            return json.dumps(doc, indent=2)

        except Exception as e:
            return json.dumps({"error": f"Failed to fetch {key}: {e}"}, indent=2)

    elif source == "ppt":
        # List PPT files for this ticker
        prefix = f"{ticker_upper}/"
        try:
            keys = list_s3_prefix(S3_VECTOR_BUCKET_PRESENTATION, prefix)
        except Exception as e:
            return json.dumps({"error": f"Failed to list PPT bucket: {e}"}, indent=2)

        if not keys:
            return json.dumps({
                "error": f"No PPT files found for {ticker_upper}",
                "note": "PPT data not available for this ticker",
            }, indent=2)

        # Find the best matching file (quarter/fy hint in filename)
        quarter_num = quarter.replace("Q", "").strip() if quarter else ""
        fy_short = fy.replace("FY", "").strip() if fy else ""
        best_key = None
        for key in keys:
            fname = key.lower()
            if (quarter_num and quarter_num in fname) or (fy_short and fy_short in fname):
                best_key = key
                break
        if not best_key:
            best_key = keys[-1]  # fall back to latest

        try:
            doc = get_s3_object(S3_VECTOR_BUCKET_PRESENTATION, best_key)
            if doc is None:
                return json.dumps({"error": f"File not found: {best_key}"}, indent=2)

            if section:
                section_lower = section.lower()
                if section_lower == "tables":
                    tables = {}
                    for page_key, page_data in doc.items():
                        if isinstance(page_data, dict) and page_data.get("tables"):
                            tables[page_key] = page_data["tables"]
                    return json.dumps(tables, indent=2)
                elif section_lower == "financial_data":
                    fin_pages = {}
                    for page_key, page_data in doc.items():
                        if isinstance(page_data, dict) and page_data.get("slide_type") == "financial_data":
                            fin_pages[page_key] = page_data
                    return json.dumps(fin_pages, indent=2)
                elif section_lower.startswith("page"):
                    page_num = section_lower.replace("page", "").strip()
                    page_key = f"page {page_num}"
                    return json.dumps(doc.get(page_key, {"error": f"Page {page_num} not found"}), indent=2)

            return json.dumps(doc, indent=2)
        except Exception as e:
            return json.dumps({"error": f"Failed to fetch PPT for {ticker_upper}: {e}"}, indent=2)

    elif source == "broker":
        period = f"{quarter}{fy}"
        prefix = f"{S3_SOURCE_PREFIX_BROKER}/{ticker_upper}/{period}/"
        try:
            keys = list_s3_prefix(S3_SOURCE_BUCKET, prefix)
        except Exception as e:
            return json.dumps({"error": f"Failed to list broker bucket: {e}"}, indent=2)

        main_keys = [k for k in keys if k.split("/")[-1].startswith("Main_")]
        if not main_keys:
            return json.dumps({
                "error": f"No broker reports found for {ticker_upper} {period}",
                "note": "Available data lives under aiBrokerReport_output/{TICKER}/{PERIOD}/",
            }, indent=2)

        docs = []
        for key in main_keys:
            doc = get_s3_object(S3_SOURCE_BUCKET, key)
            if doc is not None:
                docs.append(doc)

        if not docs:
            return json.dumps({"error": f"Failed to fetch broker reports for {ticker_upper} {period}"}, indent=2)

        return json.dumps(docs if len(docs) > 1 else docs[0], indent=2)

    else:
        return json.dumps({"error": f"Unknown source: {source}. Use 'concall', 'ppt', or 'broker'."}, indent=2)


# ---------------------------------------------------------------------------
# Layer 1 | S3 source bucket (raw per-facet files) — get_source_data
# ---------------------------------------------------------------------------

_CONCALL_DEFAULT_FACETS = ["summary", "positive", "negative", "clusters"]


@mcp.tool()
def get_source_data(
    source: str,
    ticker: str,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    facets: Optional[list[str]] = None,
) -> str:
    """Fetch complete single-company-quarter data by reading the raw per-facet
    source files directly from S3 (NOT the vector DB).

    Deterministic and complete — prefer this over the retrieval mode of
    get_earnings_data / get_broker_data / get_presentation_data when you want
    EVERYTHING for one company-quarter. (The vector tools do semantic SEARCH and
    can silently under-return on single-call fetches.)

    Requires quarter + fy (e.g. "Q4" + "FY26").

    source="concall" — earnings-call facets from aiConcall_output/{TICKER}/{Q}{FY}/.
      facets (default summary+positive+negative+clusters):
        summary  -> OverallSummary_*.txt (narrative text)
        positive -> Pos_*.json   -> [{name, details, sentiment}]
        negative -> Neg_*.json   -> [{name, details, sentiment}]
        clusters -> Clusters_*.json -> [{theme_name, details}]  (analyst Q&A)
        plan     -> Plan_*.json  (planned_actions: [str])
        exec     -> Exec_*.json  (executed_actions: [str])
        wtt      -> WTT_*.json   (assessments: [{planned_action, content_tag, tags, deviation_assessment}])
        evidence -> Main_*.json  (~160 raw chunks; large -- request explicitly)
      Also returns broadcast_date (from TTMetaData_*.json).
      NOTE: themes have NO child_count (that was a vector-DB-only field).

    source="broker" — every broker report from aiBrokerReport_output/{TICKER}/{Q}{FY}/.
      Returns one entry per report: broker_name, date_of_recommendation, rating,
      target_price, previous_target_price, current_market_price,
      price_movement_potential, investment_hypothesis, risk_factors, catalysts,
      page_themes. Each report carries its own date so callers can drop pre-results notes.

    source="ppt" — investor presentation from aiPPT_output/{TICKER}/{Q}{FY}/PPT_*.json
      (page-keyed slides with slide_type / headings / tables / charts / slide_summary).

    Returns JSON. On a missing run/quarter: {"error": ..., "available_quarters": [...]}.
    """
    src = source.lower()
    tkr = ticker.upper()
    if not quarter or not fy:
        return json.dumps({"error": "quarter and fy are required (e.g. 'Q4' + 'FY26')."}, indent=2)
    period = f"{quarter}{fy}"

    # ---- CONCALL ----
    if src == "concall":
        runs = list_s3_runs(tkr)
        match = next((r for r in runs if r["quarter"] == quarter and r["fy"] == fy), None)
        if not match:
            return json.dumps({
                "error": f"No concall run found for {tkr} {period}",
                "available_quarters": [f"{r['quarter']}{r['fy']}" for r in runs],
            }, indent=2)
        run_name = match["run_name"]
        base = f"{S3_SOURCE_PREFIX}/{tkr}/{period}/"
        sel = [f.lower() for f in (facets or _CONCALL_DEFAULT_FACETS)]
        result: dict = {"ticker": tkr, "period": period, "source": "concall",
                        "run_name": run_name, "mode": "raw_files"}

        meta = get_s3_object(S3_SOURCE_BUCKET, f"{base}TTMetaData_{run_name}.json")
        if isinstance(meta, dict) and meta.get("broadcast_time"):
            result["broadcast_date"] = meta["broadcast_time"]

        def _themes(fname: str, sentiment: str) -> list:
            raw = get_s3_object(S3_SOURCE_BUCKET, f"{base}{fname}_{run_name}.json")
            out = []
            if isinstance(raw, list):
                for t in raw:
                    if isinstance(t, dict):
                        out.append({
                            "name": t.get("Name") or t.get("name") or t.get("theme_name"),
                            "details": t.get("Details") or t.get("details"),
                            "sentiment": sentiment,
                        })
            return out

        if "summary" in sel:
            result["summary"] = get_s3_text(S3_SOURCE_BUCKET, f"{base}OverallSummary_{run_name}.txt")
        if "positive" in sel:
            result["positive_themes"] = _themes("Pos", "positive")
        if "negative" in sel:
            result["negative_themes"] = _themes("Neg", "negative")
        if "clusters" in sel:
            cl = get_s3_object(S3_SOURCE_BUCKET, f"{base}Clusters_{run_name}.json")
            result["analyst_clusters"] = ([
                {"theme_name": c.get("theme_name") or c.get("Name"),
                 "details": c.get("details") or c.get("Details")}
                for c in cl if isinstance(c, dict)
            ] if isinstance(cl, list) else [])
        if "plan" in sel:
            pl = get_s3_object(S3_SOURCE_BUCKET, f"{base}Plan_{run_name}.json")
            result["planned_actions"] = pl.get("planned_actions", []) if isinstance(pl, dict) else []
        if "exec" in sel:
            ex = get_s3_object(S3_SOURCE_BUCKET, f"{base}Exec_{run_name}.json")
            result["executed_actions"] = ex.get("executed_actions", []) if isinstance(ex, dict) else []
        if "wtt" in sel:
            wtt = get_s3_object(S3_SOURCE_BUCKET, f"{base}WTT_{run_name}.json")
            result["wtt"] = ({
                "num_future_calls": wtt.get("num_future_calls"),
                "is_complete": wtt.get("is_complete"),
                "assessments": wtt.get("assessments", []),
            } if isinstance(wtt, dict) else None)
        if "evidence" in sel:
            ev = get_s3_object(S3_SOURCE_BUCKET, f"{base}Main_{run_name}.json")
            result["evidence"] = ev if isinstance(ev, list) else []
        return json.dumps(result, indent=2)

    # ---- BROKER ----
    if src == "broker":
        prefix = f"{S3_SOURCE_PREFIX_BROKER}/{tkr}/{period}/"
        keys = list_s3_prefix(S3_SOURCE_BUCKET, prefix)
        main_keys = [k for k in keys if k.split("/")[-1].startswith("Main_")]
        if not main_keys:
            return json.dumps({
                "error": f"No broker reports found for {tkr} {period}",
                "note": f"Expected under {prefix}",
            }, indent=2)
        reports = []
        for k in main_keys:
            doc = get_s3_object(S3_SOURCE_BUCKET, k)
            if not isinstance(doc, dict):
                continue
            companies = doc.get("companies") or []
            co = companies[0] if companies else {}
            reports.append({
                "broker_name": doc.get("broker_name"),
                "analyst_names": doc.get("analyst_names"),
                "date_of_recommendation": doc.get("date_of_recommendation"),
                "rating": co.get("rating"),
                "target_price": co.get("target_price"),
                "previous_target_price": co.get("previous_target_price"),
                "current_market_price": co.get("current_market_price"),
                "price_movement_potential": co.get("price_movement_potential"),
                "investment_hypothesis": co.get("investment_hypothesis"),
                "risk_factors": co.get("risk_factors"),
                "catalysts": co.get("catalysts"),
                "page_themes": [
                    {"theme_name": t.get("theme_name"),
                     "paragraph": t.get("paragraph"),
                     "concept_keywords": t.get("concept_keywords"),
                     "numeric_highlights": t.get("numeric_highlights")}
                    for t in (doc.get("page_themes") or []) if isinstance(t, dict)
                ],
            })
        return json.dumps({"ticker": tkr, "period": period, "source": "broker",
                           "count": len(reports), "reports": reports}, indent=2)

    # ---- PPT ----
    if src == "ppt":
        prefix = f"{S3_SOURCE_PREFIX_PPT}/{tkr}/{period}/"
        keys = list_s3_prefix(S3_SOURCE_BUCKET, prefix)
        ppt_keys = [k for k in keys if k.split("/")[-1].startswith("PPT_")]
        if not ppt_keys:
            return json.dumps({
                "error": f"No PPT found for {tkr} {period}",
                "note": "PPT not available for this ticker-quarter",
            }, indent=2)
        doc = get_s3_object(S3_SOURCE_BUCKET, ppt_keys[0])
        if not isinstance(doc, dict):
            return json.dumps({"error": f"Failed to fetch PPT for {tkr} {period}"}, indent=2)
        return json.dumps({"ticker": tkr, "period": period, "source": "ppt",
                           "presentation": doc}, indent=2)

    return json.dumps({"error": f"Unknown source: {source}. Use 'concall', 'broker', or 'ppt'."}, indent=2)


# ===========================================================================
# LAYER 1 — DOMAIN DATA: POSTGRESQL (price data)
#
# Adding a new DB source:
#   1. Create <domain>_client.py alongside pg_client.py
#   2. Add PG_<DOMAIN>_* vars to config.py
#   3. Add tools in a new section below this one
#   4. Extend health_check() with the new client's health function
# ===========================================================================


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL — get_index_prices
# ---------------------------------------------------------------------------


@mcp.tool()
def get_index_prices(
    mode: str,
    ticker: Optional[str] = None,
    trade_date: Optional[str] = None,
    tickers: Optional[list[str]] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    limit: int = 1000,
) -> str:
    """Daily OHLCV data for market indices (NIFTY 50, SENSEX, sector indices).

    Queries the index_price_data PostgreSQL table. Two modes:

    mode="by_ticker" (time-series for one index):
        Required: ticker (e.g. "NIFTY 50", "NIFTY BANK", "NIFTY IT").
        Optional: start_date, end_date (YYYY-MM-DD). Results ordered ASC by date.
        Use for: charting, momentum analysis, earnings-date price reactions.
        Tip: limit=252 returns approximately one trading year of data.

    mode="by_date" (cross-section on one calendar date):
        Required: trade_date (YYYY-MM-DD).
        Optional: tickers list to narrow results. Omit for all indices on that date.
        Use for: market snapshot on a specific date, sector-level index comparison.

    Columns returned: date, ticker, name, exchange, open, high, low, close, volume, last_updated.

    Args:
        mode: "by_ticker" | "by_date". Required.
        ticker: Index ticker for by_ticker mode (e.g. "NIFTY 50").
        trade_date: Calendar date for by_date mode (YYYY-MM-DD).
        tickers: Optional list of index tickers to filter in by_date mode.
        start_date: Start date filter for by_ticker mode (YYYY-MM-DD, inclusive).
        end_date: End date filter for by_ticker mode (YYYY-MM-DD, inclusive).
        limit: Row cap, 1–10000. Default 1000.

    Returns:
        JSON array of OHLCV rows. Returns [] if no data found.
        Returns {"error": "..."} if mode is invalid or required params are missing.
    """
    if mode == "by_ticker":
        if not ticker:
            return json.dumps({"error": "ticker is required for mode='by_ticker'"})
        try:
            rows = query_index_prices_by_ticker(ticker, start_date, end_date, limit)
            return json.dumps(rows)
        except Exception as e:
            return json.dumps({"error": str(e)})
    elif mode == "by_date":
        if not trade_date:
            return json.dumps({"error": "trade_date is required for mode='by_date'"})
        try:
            rows = query_index_prices_by_date(trade_date, tickers, limit)
            return json.dumps(rows)
        except Exception as e:
            return json.dumps({"error": str(e)})
    else:
        return json.dumps({"error": f"Unknown mode '{mode}'. Use 'by_ticker' or 'by_date'."})


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL — get_stock_prices
# ---------------------------------------------------------------------------


@mcp.tool()
def get_stock_prices(
    mode: str,
    ticker: Optional[str] = None,
    trade_date: Optional[str] = None,
    tickers: Optional[list[str]] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    limit: int = 1000,
) -> str:
    """Daily OHLCV data for NSE-listed stocks from merged_historical_data_with_rics.

    Queries the merged_historical_data_with_rics PostgreSQL table. Two modes:

    mode="by_ticker" (time-series for one stock):
        Required: ticker (e.g. "RELIANCE", "TATASTEEL", "DLF").
        Optional: start_date, end_date (YYYY-MM-DD). Results ordered ASC by date.
        Use for: earnings reaction windows, 52-week momentum, pre/post event analysis.
        Tip: limit=252 returns approximately one trading year of data.

    mode="by_date" (all stocks on one calendar date):
        Required: trade_date (YYYY-MM-DD).
        Optional: tickers list to narrow. Omit for full market snapshot (use sparingly).
        Use for: peer group price comparison on a specific date.

    Columns returned: date, ticker, ric, open, high, low, close, volume, last_updated.
    The ric column is the Reuters Instrument Code for cross-referencing external data.

    Args:
        mode: "by_ticker" | "by_date". Required.
        ticker: NSE ticker for by_ticker mode (e.g. "RELIANCE").
        trade_date: Calendar date for by_date mode (YYYY-MM-DD).
        tickers: Optional list of NSE tickers to filter in by_date mode.
        start_date: Start date filter (YYYY-MM-DD, inclusive).
        end_date: End date filter (YYYY-MM-DD, inclusive).
        limit: Row cap, 1–10000. Default 1000.

    Returns:
        JSON array of OHLCV rows. Returns [] if no data found.
        Returns {"error": "..."} if mode is invalid or required params are missing.
    """
    if mode == "by_ticker":
        if not ticker:
            return json.dumps({"error": "ticker is required for mode='by_ticker'"})
        try:
            rows = query_stock_prices_by_ticker(ticker, start_date, end_date, limit)
            return json.dumps(rows)
        except Exception as e:
            return json.dumps({"error": str(e)})
    elif mode == "by_date":
        if not trade_date:
            return json.dumps({"error": "trade_date is required for mode='by_date'"})
        try:
            rows = query_stock_prices_by_date(trade_date, tickers, limit)
            return json.dumps(rows)
        except Exception as e:
            return json.dumps({"error": str(e)})
    else:
        return json.dumps({"error": f"Unknown mode '{mode}'. Use 'by_ticker' or 'by_date'."})


def _resolve_tickers(
    ticker: Optional[str],
    tickers: Optional[list[str]],
) -> list[str]:
    """Collapse single-ticker and multi-ticker args into one list."""
    if not ticker and not tickers:
        raise ValueError("Provide ticker (single) or tickers (list).")
    return [ticker] if ticker else list(tickers)  # type: ignore[arg-type]


# ===========================================================================
# LAYER 1 — DOMAIN DATA: POSTGRESQL (quant scores + fundamentals)
# DB      : windmill (wm-prod-internal-postgres)
# Client  : pg_quant_client.py
# Tables  : scores_quality_clean_scores, scores_momentum_clean_scores,
#           scores_momentum_rs_one_yr, scores_value_clean_scores,
#           scores_short_term_growth_clean_scores,
#           rebal_data_dump_merged (CollateAll full dump — latest snapshot),
#           negative_list_raw_data
# Latest  : 2026-06-04 (scores), 2026-06-03 (dump)
# ===========================================================================


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL (quant scores) — get_factor_scores
# ---------------------------------------------------------------------------


@mcp.tool()
def get_factor_scores(
    ticker: Optional[str] = None,
    tickers: Optional[list[str]] = None,
    factors: Optional[list[str]] = None,
    rebal_date: Optional[str] = None,
    sector_rank: bool = False,
) -> str:
    """Factor scores (Quality / Momentum / RS / Value / STG) for one or more NSE stocks.

    Queries the windmill PostgreSQL DB (scores_*_clean_scores tables). Returns
    per-ticker, per-factor: score, percentile rank, bucket (0–4), and number of
    metrics that went into the score.

    Bucket interpretation (higher = more attractive signal):
      4 = top decile  |  3 = above average  |  2 = average
      1 = below average  |  0 = bottom decile

    Use ticker for a single stock or tickers list for peer comparison.
    factors defaults to all five if not specified.

    Args:
        ticker: Single NSE ticker (e.g. "RELIANCE"). Use this or tickers, not both.
        tickers: List of NSE tickers for peer comparison (e.g. ["HDFCBANK","ICICIBANK"]).
        factors: Which factors to return. Default: all five.
                 Options: "quality" | "momentum" | "rs" | "value" | "stg"
        rebal_date: Rebalance date to query (YYYY-MM-DD). Default: latest available (2026-04-13).
        sector_rank: If true, also return the ticker's percentile rank within its GICS sector.
                     Adds one DB query per factor per ticker. Default false.

    Returns:
        JSON dict keyed by ticker. Each entry has:
          rebal_date, ticker, ric, full_name, gics_sector_name, mcap_scaled_in_cr,
          factors: { <factor>: { score, score_rank, score_percentile_rank, bucket,
                                  number_of_metrics_available [, sector_percentile_rank] } }
        Returns {"error": "..."} on invalid input or DB failure.

    Examples:
        Single stock, all factors:
          get_factor_scores(ticker="RELIANCE")
        Peer comparison, two factors:
          get_factor_scores(tickers=["HDFCBANK","ICICIBANK"], factors=["quality","momentum"])
        With sector rank:
          get_factor_scores(ticker="TCS", factors=["quality"], sector_rank=True)
    """
    if not ticker and not tickers:
        return json.dumps({"error": "Provide ticker (single) or tickers (list)."})

    tkr_list = [ticker] if ticker else tickers
    factor_list = factors if factors else list(FACTOR_TABLE_MAP.keys())
    invalid = [f for f in factor_list if f not in FACTOR_TABLE_MAP]
    if invalid:
        return json.dumps({
            "error": f"Unknown factor(s): {invalid}. Valid: {list(FACTOR_TABLE_MAP.keys())}"
        })

    try:
        result = query_factor_scores(tkr_list, factor_list, rebal_date, sector_rank)
        return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL (quant scores) — get_factor_leaderboard
# ---------------------------------------------------------------------------


@mcp.tool()
def get_factor_leaderboard(
    factor: str,
    direction: str = "top",
    top_n: int = 20,
    sector: Optional[str] = None,
    broad_sector: Optional[str] = None,
    min_mcap_cr: Optional[float] = None,
    rebal_date: Optional[str] = None,
) -> str:
    """Ranked list of stocks by a single factor score — the quant screen tool.

    Queries the windmill PostgreSQL DB (scores_*_clean_scores tables). Returns
    the top (or bottom) N stocks ranked by factor score on the latest rebal date,
    with optional filters by GICS sector, broad sector, or market cap floor.

    Args:
        factor: Which factor to rank by. Required.
                "quality" | "momentum" | "rs" | "value" | "stg"
        direction: "top" = highest-scoring stocks first (default).
                   "bottom" = lowest-scoring stocks first (identifies laggards).
        top_n: Number of stocks to return. Default 20, max 1000.
        sector: GICS sector name filter (e.g. "Information Technology", "Financials",
                "Consumer Discretionary", "Health Care"). Case-sensitive.
        broad_sector: Coarser filter — "financials" or "non_financials".
                      Always available even when GICS sector is null.
        min_mcap_cr: Market cap floor in ₹ Crore (e.g. 500.0 for ₹500 Cr+).
        rebal_date: Rebalance date (YYYY-MM-DD). Default: latest available.

    Returns:
        JSON array of stocks, each with:
          rebal_date, ticker, ric, full_name, isin,
          gics_sector_name, gics_industry_group_name, broad_sector,
          mcap_scaled_in_cr, mcap_rank,
          factor, score, score_rank, score_percentile_rank, bucket,
          number_of_metrics_available
        Returns {"error": "..."} on invalid input or DB failure.

    Examples:
        Top 10 quality stocks overall:
          get_factor_leaderboard(factor="quality", top_n=10)
        Top momentum stocks in IT sector:
          get_factor_leaderboard(factor="momentum", sector="Information Technology")
        Bottom value stocks above ₹500 Cr mcap:
          get_factor_leaderboard(factor="value", direction="bottom", min_mcap_cr=500)
        Top STG stocks in financials:
          get_factor_leaderboard(factor="stg", broad_sector="financials", top_n=15)
    """
    if factor not in FACTOR_TABLE_MAP:
        return json.dumps({
            "error": f"Unknown factor '{factor}'. Valid: {list(FACTOR_TABLE_MAP.keys())}"
        })
    if direction not in ("top", "bottom"):
        return json.dumps({"error": "direction must be 'top' or 'bottom'."})

    try:
        rows = query_factor_leaderboard(
            factor, direction, top_n, sector, broad_sector, min_mcap_cr, rebal_date
        )
        return json.dumps({
            "factor": factor,
            "direction": direction,
            "rebal_date": rows[0]["rebal_date"] if rows else None,
            "count": len(rows),
            "filters": {
                "sector": sector,
                "broad_sector": broad_sector,
                "min_mcap_cr": min_mcap_cr,
            },
            "results": rows,
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# Layer 1 | PostgreSQL (quant) — get_fundamentals
@mcp.tool()
def get_fundamentals(
    ticker: str | None = None,
    tickers: list[str] | None = None,
    rebal_date: str | None = None,
) -> str:
    """
    Fetch fundamental financial metrics for one or more stocks from the
    rebal_data_dump_merged table.

    Returns revenue, EPS, operating margins, ROE, ROCE, D/E, FCF, analyst
    consensus (buy/hold/sell ratios + 3-month changes), MF ownership count,
    and PE ratio (TTM and forward). Use this alongside get_factor_scores and
    get_stock_technicals for a comprehensive quant snapshot.

    Args:
        ticker:     Single NSE ticker (e.g., "RELIANCE"). Use ticker or tickers.
        tickers:    List of NSE tickers (e.g., ["RELIANCE", "KEI", "ABB"]).
                    Max 200. Preferred for batch portfolio analysis.
        rebal_date: Date for which to fetch data (YYYY-MM-DD).
                    Defaults to the latest available rebal_date in the table.

    Returns:
        JSON array — one dict per ticker found, with keys:
        ticker, full_name, ric, rebal_date,
        total_revenue_2024/2025/2026, total_revenue_actvalue_2025/2026, total_revenue_median_2026,
        three_year_revenue_growth, fy1_total_revenue_growth_estimate,
        eps_2024/2025/2026, eps_actvalue_2025/2026, eps_median_2026, three_year_eps_growth,
        fy1_eps_growth_estimate, fy1/fy2_eps_growth_estimate_via_smart_estimate,
        operating_profit_2024/2025/2026, operating_profit_margin_2024/2025/2026,
        net_income_2024/2025/2026/ltm,
        roe_2024/2025/2026, roce_2024/2025/2026,
        debt_to_equity_2024/2025/2026, total_equity_2024/2025/2026, total_capital_2024/2025/2026,
        free_cash_flow_2024/2025/2026, fcf_actvalue_2025/2026, fcf_median_2026,
        three_year_fcf_growth, fcf_1_year_growth_estimate,
        num_recommendations, buy_ratio, hold_ratio, sell_ratio, rec_days_since_new,
        num_recommendations_3m_ago, buy_ratio_3m_ago, hold_ratio_3m_ago, sell_ratio_3m_ago,
        delta_buy (computed), delta_sell (computed),
        pe (TTM, from negative_list_raw_data), raw_fwd_pe, pe_median,
        raw_sdp (StarMine 1-yr default probability — from rebal_data_dump_merged),
        fwd_pe_1y_via_smart_estimate, fwd_pe_2y_via_smart_estimate
          (forward P/E via Refinitiv Smart Estimate — more reliable than raw_fwd_pe),
        eps_smart_estimate_2027, eps_smart_estimate_2028
          (absolute EPS Smart Estimate values for FY2027/2028).
        Revenue/profit values are in INR crores where applicable.
    """
    if not ticker and not tickers:
        return json.dumps({"error": "Provide ticker or tickers."})

    tkr_list = []
    if ticker:
        tkr_list.append(ticker.upper())
    if tickers:
        tkr_list.extend([t.upper() for t in tickers])
    tkr_list = list(dict.fromkeys(tkr_list))  # deduplicate, preserve order

    try:
        rows = query_rebal_fundamentals(tkr_list, rebal_date)
        return json.dumps(rows, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL (quant scores) — get_shareholding_data
# ---------------------------------------------------------------------------


@mcp.tool()
def get_shareholding_data(
    ticker: Optional[str] = None,
    tickers: Optional[list[str]] = None,
) -> str:
    """
    MF ownership %, promoter pledging, DII/FII shareholding flows, and
    institutional eligibility flags for one or more NSE-listed stocks.

    Queries rebal_data_dump_merged (CollateAll snapshot). Returns the latest
    available rebalancing snapshot — not a time series.

    Use this tool when the query involves:
    - "MF ownership", "how much do mutual funds own", "institutional holding %" →
      mf_shareholding_pct_t and dii_shareholding_pct_t
    - "promoter pledge", "pledging risk" → promoter_pledged_shareholding_pct_t
    - "institutional eligibility", "MF-SDP check", "is it investable" →
      mf_sdp_check_all_cap (pass=1, fail=0)
    - "FII flows", "foreign ownership change" → fii_shareholding_pct_abs_change
    - smart-money and risk-screen skills

    Args:
        ticker:  Single NSE ticker (e.g., "HDFCBANK").
        tickers: List of NSE tickers (max 200). Preferred for batch queries.

    Returns:
        JSON array — one dict per ticker found, with keys:
        ticker, ric, full_name, dump_date,
        mcap_rank_trading_universe, mcap_scaled_in_cr,
        gics_sector_name, broad_sector,
        mf_shareholding_pct_t (% total shares owned by MFs),
        mf_shareholding_pct_abs_change (QoQ change in MF %),
        dii_shareholding_pct_t, dii_shareholding_pct_abs_change,
        fii_shareholding_pct_t, fii_shareholding_pct_abs_change,
        promoter_shareholding_pct_t, promoter_shareholding_pct_abs_change,
        promoter_pledged_shareholding_pct_t (null if no pledging),
        pledged_shareholding_pct_t (null if no pledging),
        pledged_shareholding_pct_abs_change,
        mf_sdp_check_all_cap (1=pass, 0=fail — MF%>2% AND StarMine SDP<20%),
        mf_sdp_check_smallcap (1=pass, 0=fail — for rank>250 stocks only),
        promoter_pledge_flag (1=pass, 0=fail — pledge within 75th percentile),
        mf_sdp_all_cap_fail_comment, mf_sdp_small_fail_comment,
        promoter_pledge_fail_comment,
        raw_sdp (StarMine 1-yr default probability — lower is safer),
        raw_roe_percent, ptt_fail (1=not PTT-restricted, 0=restricted).
    """
    if not ticker and not tickers:
        return json.dumps({"error": "Provide ticker or tickers."})
    tkr_list = _resolve_tickers(ticker, tickers)
    try:
        rows = query_shareholding_data(tkr_list)
        return json.dumps(rows, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL (quant scores) — screen_stocks
# ---------------------------------------------------------------------------


@mcp.tool()
def screen_stocks(
    sector: Optional[str] = None,
    broad_sector: Optional[str] = None,
    min_quality_bucket: Optional[int] = None,
    min_momentum_bucket: Optional[int] = None,
    min_value_bucket: Optional[int] = None,
    min_mf_shareholding_pct: Optional[float] = None,
    min_mcap_cr: Optional[float] = None,
    max_mcap_cr: Optional[float] = None,
    eligibility_filter: bool = False,
    sort_factor: Optional[str] = None,
    direction: str = "top",
    top_n: int = 20,
) -> str:
    """
    Multi-criteria stock screener using the CollateAll full dump
    (rebal_data_dump_merged). Filters the 1,100-stock universe by any
    combination of sector, factor quality thresholds, MF ownership, and
    market cap — returns a ranked list ready for analyst review.

    Use for skills: sector-scan (multi-criteria), risk-screen (eligibility gate),
    conviction-check (universe generation), peer-quant-compare (build peer set).

    Filter parameters (all optional — combine freely):
        sector                — GICS sector name, case-sensitive
                                (e.g. "Information Technology", "Financials",
                                "Consumer Staples", "Health Care", "Industrials",
                                "Consumer Discretionary", "Energy", "Materials",
                                "Real Estate", "Communication Services", "Utilities")
        broad_sector          — Internal classification: "financials" | "non_financials"
        min_quality_bucket    — Minimum quality bucket 0–4 (4=top decile). Use 3 for
                                "quality stocks"; use 2 for "decent quality".
        min_momentum_bucket   — Minimum momentum bucket 0–4.
        min_value_bucket      — Minimum value bucket 0–4.
        min_mf_shareholding_pct — Minimum % of total shares owned by mutual funds
                                (e.g. 2.0 = "at least 2% MF ownership").
        min_mcap_cr           — Market cap floor in ₹ Crore (e.g. 5000 = ₹5,000 Cr).
        max_mcap_cr           — Market cap ceiling in ₹ Crore.
        eligibility_filter    — If True, restrict to stocks that pass BOTH
                                mf_sdp_check_all_cap (MF%>2% AND SDP<20%) AND
                                promoter_pledge_flag (pledge ≤ 75th percentile).
                                Use for institutional screening.

    Sorting parameters:
        sort_factor — Sort key: "quality" | "momentum" | "value" | "stg" | "rs"
                      Defaults to "quality" if not specified.
        direction   — "top" (highest score first) | "bottom" (lowest score first).
        top_n       — Max results to return (default 20, max 200).

    Returns:
        JSON array — one dict per stock, with keys:
        ticker, ric, full_name, dump_date,
        mcap_rank_trading_universe, mcap_scaled_in_cr,
        gics_sector_name, broad_sector,
        quality_score, quality_bucket, momentum_score, momentum_bucket,
        value_score, value_bucket, stg_score, stg_bucket,
        rs1yr_score, rs1yr_bucket,
        mf_shareholding_pct_t, mf_sdp_check_all_cap, promoter_pledge_flag,
        raw_sdp, fwd_pe_1y_via_smart_estimate, eps_smart_estimate_2027,
        ptt_fail, roe_bottom_10_perc_flag, sdp_fail_flag.
        Sorted by sort_factor (direction). Null scores sorted last.
    """
    sf = sort_factor or "quality"
    valid_factors = {"quality", "momentum", "value", "stg", "rs"}
    if sf not in valid_factors:
        return json.dumps({"error": f"sort_factor must be one of {sorted(valid_factors)}"})

    try:
        rows = query_screen_stocks(
            sector=sector,
            broad_sector=broad_sector,
            min_quality_bucket=min_quality_bucket,
            min_momentum_bucket=min_momentum_bucket,
            min_value_bucket=min_value_bucket,
            min_mf_shareholding_pct=min_mf_shareholding_pct,
            min_mcap_cr=min_mcap_cr,
            max_mcap_cr=max_mcap_cr,
            eligibility_filter=eligibility_filter,
            sort_factor=sf,
            direction=direction,
            top_n=top_n,
        )
        return json.dumps(rows, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ===========================================================================
# LAYER 1 — DOMAIN DATA: POSTGRESQL (market structure)
# DB      : windmill (wm-prod-internal-postgres)
# Client  : pg_market_client.py
# Tables  : historical_stock_indicators, nse_asm_list, nse_gsm_list,
#           liquidity_check, index_constituents_monthly
# Latest  : 2026-04-20 (technicals), 2026-04-20 (ASM/GSM), 2026-04-10 (liquidity),
#           2026-04-09 (index constituents)
# ===========================================================================


# Layer 1 | PostgreSQL (market structure) — get_index_constituents
@mcp.tool()
def get_index_constituents(
    index_name: str,
    market_cap_bucket: str | None = None,
    snapshot_date: str | None = None,
) -> str:
    """
    Fetch the constituent stocks of an NSE index for a given snapshot date.

    Use this tool when the user asks which stocks are in an index, or wants
    to filter a universe to large/mid/small cap members of a specific index.

    Args:
        index_name:        NSE index name. Available: "NIFTY 100", "NIFTY MIDCAP 150",
                           "NIFTY SMALLCAP 250", "NIFTY MICROCAP 250".
                           Use exact name — case-sensitive.
        market_cap_bucket: Optional filter. "Large Cap" | "Mid Cap" | "Small Cap".
        snapshot_date:     YYYY-MM-DD. Default: latest available (2026-04-09).

    Returns:
        JSON list of {snapshot_date, index_name, symbol, company_name, isin, market_cap_bucket}.

    Examples:
        get_index_constituents(index_name="NIFTY 100")
        get_index_constituents(index_name="NIFTY 100", market_cap_bucket="Large Cap")
        get_index_constituents(index_name="NIFTY MIDCAP 150")
    """
    try:
        rows = query_index_constituents(
            index_name=index_name,
            market_cap_bucket=market_cap_bucket,
            snapshot_date=snapshot_date,
        )
        return json.dumps({
            "index_name": index_name,
            "snapshot_date": rows[0]["snapshot_date"] if rows else snapshot_date,
            "count": len(rows),
            "filters": {"market_cap_bucket": market_cap_bucket},
            "constituents": rows,
        }, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# Layer 1 | PostgreSQL (market structure) — get_liquidity_profile
@mcp.tool()
def get_liquidity_profile(
    ticker: str | None = None,
    tickers: list[str] | None = None,
) -> str:
    """
    Fetch the liquidity profile for one or more NSE-listed stocks.

    Use this to check if a stock is investable at institutional scale before
    making a recommendation. Liquid stocks (>₹10 Cr avg daily turnover) can
    absorb institutional-size orders; illiquid stocks cannot.

    Args:
        ticker:  Single NSE ticker (e.g. "DLF"). Use ticker OR tickers, not both.
        tickers: List of NSE tickers (e.g. ["DLF","GODREJPROP","PRESTIGE"]).

    Returns:
        JSON dict keyed by ticker. Each entry has:
          avg_liq_in_cr, liq_perc_days_rpt, liq_one_mil_perc_rpt, liq_max_rpt,
          raw_turnover_mean_scaled_in_cr, lookback_start_date, lookback_end_date,
          liquidity_grade ("high" >10 Cr avg | "medium" 1–10 Cr | "low" <1 Cr)

    Examples:
        get_liquidity_profile(ticker="HDFCBANK")
        get_liquidity_profile(tickers=["DLF","GODREJPROP","PRESTIGE"])
    """
    try:
        ticker_list = _resolve_tickers(ticker, tickers)
        result = query_liquidity_profile(ticker_list)
        return json.dumps({"count": len(result), "results": result}, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ---------------------------------------------------------------------------
# Layer 1 | PostgreSQL (market structure) — get_stock_eligibility
# ---------------------------------------------------------------------------


@mcp.tool()
def get_stock_eligibility(
    ticker: Optional[str] = None,
    tickers: Optional[list[str]] = None,
) -> str:
    """
    Institutional eligibility flags for one or more NSE-listed stocks.

    Queries rebal_data_dump_merged (CollateAll snapshot). Returns a set of
    binary pass/fail flags used to gate institutional investment, with fail
    comments explaining each rejection.

    Use when the query involves:
    - "Can institutions invest in this?" / "is it eligible?" → mf_sdp_check_all_cap
    - "PTT restriction" / "permitted to trade" → ptt_fail
    - "promoter pledge OK?" → promoter_pledge_flag
    - "ROE quality gate" → roe_bottom_10_perc_flag
    - "StarMine credit risk" / "SDP" → sdp_fail_flag + raw_sdp
    - risk-screen skill's eligibility layer

    All flags follow pass=1 / fail=0 convention.

    Args:
        ticker:  Single NSE ticker (e.g., "ADANIENT").
        tickers: List of NSE tickers.

    Returns:
        JSON array — one dict per ticker found, with keys:
        ticker, ric, full_name, dump_date,
        mcap_rank_trading_universe, mcap_scaled_in_cr,
        gics_sector_name, broad_sector,
        mf_sdp_check_all_cap (1=pass: MF%>2% AND SDP<20%; or rank≤100 and MF%>2%),
        mf_sdp_check_smallcap (1=pass: for rank>250 only; MF%>0.5% AND SDP<20%),
        promoter_pledge_flag (1=pass: pledge ≤ 75th percentile of cutoff universe),
        roe_bottom_10_perc_flag (1=pass: ROE above bottom decile),
        sdp_fail_flag (1=pass: StarMine default prob < 20%),
        ptt_fail (1=pass: not on NSE PTT restricted list; 0=restricted — do not trade),
        raw_sdp (StarMine 1-yr default probability — threshold 0.20),
        raw_roe_percent (ROE % from Refinitiv),
        mf_shareholding_pct_t (MF ownership % — input to mf_sdp_check),
        promoter_pledged_shareholding_pct_t,
        mf_sdp_all_cap_fail_comment, mf_sdp_small_fail_comment,
        promoter_pledge_fail_comment, quality_fail_comment, ptt_fail_comment,
        quality_score, quality_bucket, scores_bottom_comment.
    """
    if not ticker and not tickers:
        return json.dumps({"error": "Provide ticker or tickers."})
    tkr_list = _resolve_tickers(ticker, tickers)
    try:
        rows = query_stock_eligibility(tkr_list)
        return json.dumps(rows, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# Layer 1 | PostgreSQL (market structure) — get_stock_technicals
@mcp.tool()
def get_stock_technicals(
    ticker: str | None = None,
    tickers: list[str] | None = None,
    fields: list[str] | None = None,
    date: str | None = None,
) -> str:
    """
    Fetch technical price indicators for one or more NSE-listed stocks.

    Use this tool when the user asks about price-derived signals: how far a
    stock is from its peak, whether it's above the 200-day MA, RSI overbought/
    oversold status, CAGR performance, drawdown severity, or relative strength
    vs NIFTY 50.

    Args:
        ticker:  Single NSE ticker (e.g. "RELIANCE"). Use ticker OR tickers.
        tickers: List of NSE tickers for comparison.
        fields:  Specific indicators to return. Default returns key set:
                 [dist_52wk_high, dist_200d_ma, dist_all_time_high,
                  rsi_14d, volatility_3mo, volatility_1yr, cagr_1yr, cagr_3yr,
                  max_drawdown_to_date, rel_strength_nifty50, ma_50d, ma_200d]
                 Full list: dist_52wk_high, dist_200d_ma, dist_all_time_high,
                 return_3m, return_6m, return_12m, return_1yr_rolling,
                 return_3yr_rolling, return_5yr_rolling, return_daily,
                 return_weekly, return_yearly, drawdown_pct, days_in_drawdown,
                 max_drawdown_to_date, median_drawdown, volatility_3mo,
                 volatility_6mo, volatility_1yr, volatility_3yr, volatility_5yr,
                 rel_strength_nifty50, cagr, cagr_1yr, cagr_3yr, cagr_5yr,
                 cagr_10yr, ma_50d, ma_100d, ma_200d, rsi_14d
        date:    YYYY-MM-DD. Default: latest available (2026-04-20).

    Returns:
        JSON dict keyed by ticker with the requested technical fields.

    Examples:
        get_stock_technicals(ticker="HDFCBANK")
        get_stock_technicals(tickers=["TCS","INFY","HCLTECH"], fields=["rsi_14d","cagr_1yr","dist_52wk_high"])
        get_stock_technicals(ticker="RELIANCE", fields=["dist_200d_ma","max_drawdown_to_date","volatility_1yr"])
    """
    try:
        ticker_list = _resolve_tickers(ticker, tickers)
        result = query_stock_technicals(
            tickers=ticker_list,
            fields=fields,
            calc_date=date,
        )
        return json.dumps({"count": len(result), "results": result}, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# Layer 1 | PostgreSQL (market structure) — get_surveillance_status
@mcp.tool()
def get_surveillance_status(
    ticker: str | None = None,
    tickers: list[str] | None = None,
    check: str = "both",
) -> str:
    """
    Check ASM (Additional Surveillance Measure) and/or GSM (Graded Surveillance
    Measure) regulatory status for one or more NSE-listed stocks.

    ALWAYS call this tool before recommending a stock for investment. Stocks on
    ASM/GSM face trading restrictions and are high-risk from a regulatory standpoint.

    Args:
        ticker:  Single NSE ticker. Use ticker OR tickers, not both.
        tickers: List of NSE tickers (batch check for a peer group).
        check:   "asm" | "gsm" | "both" (default: "both")

    Returns:
        JSON dict keyed by ticker. Each entry has:
          surveillance_flag: "clean" | "asm_only" | "gsm_only" | "both"
          currently_on_asm: bool, asm_stage, asm_time, asm_as_on_date
          currently_on_gsm: bool, gsm_stage, gsm_time, gsm_desc, gsm_as_on_date

    Examples:
        get_surveillance_status(ticker="ADANIENT")
        get_surveillance_status(tickers=["RELIANCE","HDFCBANK","DLF"], check="asm")
        get_surveillance_status(tickers=["IREDA","NHPC","NTPC"], check="both")
    """
    try:
        ticker_list = _resolve_tickers(ticker, tickers)
        result = query_surveillance_status(ticker_list, check=check)
        return json.dumps({"count": len(result), "check": check, "results": result}, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ===========================================================================
# LAYER 1 — DOMAIN DATA: POSTGRESQL (mutual funds)
# DB      : windmill (wm-prod-internal-postgres)
# Client  : pg_mf_client.py
# Tables  : mf_nav, mf_universe, mf_constituents
# Latest  : 2026-04-20 (NAV), 2026-04-19 (universe), 2026-04-13 (holdings)
# ===========================================================================


# Layer 1 | PostgreSQL (mutual funds) — get_mf_holdings
@mcp.tool()
def get_mf_holdings(
    mode: str,
    mf_id: Optional[str] = None,
    ticker: Optional[str] = None,
    as_of: Optional[str] = None,
    min_weight: Optional[float] = None,
) -> str:
    """
    Mutual fund holdings in two modes:
      mode="by_fund"  — top holdings of a specific fund (what does this fund own?)
      mode="by_stock" — reverse lookup: which funds hold a given NSE stock, and at what weight?

    The by_stock reverse lookup reveals institutional MF accumulation — a signal
    currently unavailable from any other FinLensAI tool.

    Args:
        mode:       "by_fund" | "by_stock". Required.
        mf_id:      Fund ID (required for by_fund). Get from get_mf_universe.
                    Example: "M_HDEF" for HDFC Equity Fund.
        ticker:     NSE ticker (required for by_stock). Example: "HDFCBANK".
        as_of:      YYYY-MM-DD. Default: latest available (2026-04-13).
        min_weight: Minimum holding weight % to include (e.g. 1.0 filters to >1% holdings).

    Returns (by_fund):
        {mf_id, as_of, holding_count, holdings: [{ticker, ric, weight, type, title}]}
        Sorted descending by weight.

    Returns (by_stock):
        {ticker, as_of, fund_count, aggregate_weight, funds: [{mf_id, fund_name, amc, weight, type}]}
        Sorted descending by weight. aggregate_weight = sum of all fund weights in this stock.

    Examples:
        get_mf_holdings(mode="by_fund", mf_id="M_HDEF")
        get_mf_holdings(mode="by_fund", mf_id="M_HDEF", min_weight=1.0)
        get_mf_holdings(mode="by_stock", ticker="HDFCBANK")
        get_mf_holdings(mode="by_stock", ticker="DLF", min_weight=0.5)
    """
    try:
        if mode == "by_fund":
            if not mf_id:
                return json.dumps({"error": "mf_id is required for mode='by_fund'."})
            result = query_mf_holdings_by_fund(mf_id, as_of, min_weight)
        elif mode == "by_stock":
            if not ticker:
                return json.dumps({"error": "ticker is required for mode='by_stock'."})
            result = query_mf_holdings_by_stock(ticker, as_of, min_weight)
        else:
            return json.dumps({"error": f"Unknown mode '{mode}'. Use 'by_fund' or 'by_stock'."})
        return json.dumps(result, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# Layer 1 | PostgreSQL (mutual funds) — get_mf_nav
@mcp.tool()
def get_mf_nav(
    mf_id: Optional[str] = None,
    mf_ids: Optional[list[str]] = None,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    compute_returns: bool = True,
    limit: int = 252,
) -> str:
    """
    Fetch NAV and AUM time series for one or more mutual funds.
    Optionally computes approximate 1M/3M/6M/1Y NAV returns from the series.

    Use this to evaluate fund performance, compare competing funds,
    or check AUM trends (growing AUM = fund inflows = institutional conviction).

    Args:
        mf_id:           Single fund ID. Use mf_id OR mf_ids, not both.
                         Get fund IDs from get_mf_universe first.
        mf_ids:          List of fund IDs for multi-fund comparison.
        start_date:      YYYY-MM-DD start of series window.
        end_date:        YYYY-MM-DD end of series window.
        compute_returns: Auto-compute 1M/3M/6M/1Y NAV returns (default: true).
        limit:           Max rows per fund. Default 252 (≈1 trading year).

    Returns:
        JSON dict keyed by mf_id. Each entry:
          {latest_date, latest_nav, latest_aum, return_1m, return_3m,
           return_6m, return_1y (if compute_returns), series: [{date, nav, aum}]}

    Examples:
        get_mf_nav(mf_id="M_HDEF")
        get_mf_nav(mf_ids=["M_HDEF","M_TDYF"], compute_returns=True)
        get_mf_nav(mf_id="M_HDEF", start_date="2025-01-01", end_date="2026-04-20")
    """
    try:
        id_list = [mf_id] if mf_id else (mf_ids or [])
        if not id_list:
            return json.dumps({"error": "Provide mf_id (single) or mf_ids (list)."})
        result = query_mf_nav(id_list, start_date, end_date, limit, compute_returns)
        return json.dumps({"count": len(result), "results": result}, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# Layer 1 | PostgreSQL (mutual funds) — get_mf_universe
@mcp.tool()
def get_mf_universe(
    sector: Optional[str] = None,
    amc: Optional[str] = None,
    risk_classification: Optional[str] = None,
    active: bool = True,
    benchmark_idx: Optional[str] = None,
    name_search: Optional[str] = None,
) -> str:
    """
    Search and filter the mutual fund universe to discover fund IDs (mf_id).

    ALWAYS call this first when a user asks about a specific fund by name —
    you need the mf_id to call get_mf_nav or get_mf_holdings.

    Args:
        sector:              "Equity" | "Debt" | "Hybrid" | "Solution Oriented" | "Other".
        amc:                 AMC name partial match (case-insensitive).
                             Examples: "HDFC", "Mirae", "Axis", "SBI", "Kotak".
        risk_classification: Partial match. Examples: "Very High", "High", "Moderate", "Low".
        active:              Filter to active funds only (default: true).
        benchmark_idx:       Partial match on benchmark. Examples: "NIFTY 50", "NIFTY 500".
        name_search:         Partial match on fund name. Examples: "Flexi Cap", "Large Cap".

    Returns:
        JSON list of {mf_id, name, amc, sector, subsector, risk_classification,
                       expense_ratio, benchmark_idx, fm_names, fund_start_date_derived}.

    Examples:
        get_mf_universe(sector="Equity", amc="HDFC")
        get_mf_universe(name_search="Flexi Cap", risk_classification="Very High")
        get_mf_universe(benchmark_idx="NIFTY 50", sector="Equity")
        get_mf_universe(amc="Mirae", active=True)
    """
    try:
        rows = query_mf_universe(sector, amc, risk_classification, active, benchmark_idx, name_search)
        return json.dumps({"count": len(rows), "funds": rows}, indent=2)
    except Exception as e:
        return json.dumps({"error": str(e)})


# ===========================================================================
# LAYER 2 — CROSS-DOMAIN ANALYSIS
# ===========================================================================


# ---------------------------------------------------------------------------
# Layer 2 — analyze_divergence
# ---------------------------------------------------------------------------


@mcp.tool()
def analyze_divergence(
    ticker: str,
    quarter: str,
    fy: str,
) -> str:
    """Compare management narrative from the earnings call against news/market sentiment.

    Surfaces divergence between what management said on the call and how the
    market/media covered the same company and period. Identifies unacknowledged
    risks, market scepticism, or cases where the market is more optimistic than
    management.

    Layer 2 tool: queries 4 indexes across 2 S3 buckets (concall + news) and
    computes P/N ratios, tone classification, and divergence flags.

    Args:
        ticker: Stock ticker (e.g. "DLF").
        quarter: Quarter string (e.g. "Q3").
        fy: Fiscal year (e.g. "FY26").

    Returns:
        JSON with management_tone (label, P_ratio, N_ratio, themes),
        news_sentiment (avg_positive, avg_negative, top_themes),
        and divergence (overall_signal, flags).
    """
    query = f"{ticker} {quarter} {fy} performance outlook"
    base = _build_filters(ticker=ticker, quarter=quarter, fy=fy)
    news_base = _build_filters(ticker=ticker)

    summaries = query_indexes(query, [S3_VECTOR_INDEX_SUMMARIES], base, top_k=1)
    pos_themes = query_indexes(query, [S3_VECTOR_INDEX_THEMES],
                               {**base, "doc_type": "pos_theme"}, top_k=5)
    neg_themes = query_indexes(query, [S3_VECTOR_INDEX_THEMES],
                               {**base, "doc_type": "neg_theme"}, top_k=5)
    chunks = query_indexes(query, [S3_VECTOR_INDEX_CHUNKS],
                           {**base, "doc_type": "child"}, top_k=20)

    tags = [c.get("tag", "") for c in chunks]
    total = max(len(tags), 1)
    p_ratio = round(tags.count("P") / total, 2)
    n_ratio = round(tags.count("N") / total, 2)

    if n_ratio >= 0.5:
        mgmt_tone_label = "cautious"
    elif p_ratio >= 0.5:
        mgmt_tone_label = "bullish"
    else:
        mgmt_tone_label = "neutral"

    news_results = query_indexes(
        f"{ticker} outlook performance",
        [S3_VECTOR_INDEX_NEWS], news_base,
        top_k=15, bucket_name=S3_VECTOR_BUCKET_NEWS,
    )

    news_avg_pos, news_avg_neg = 0.0, 0.0
    divergence_flags: list[str] = []

    if news_results:
        news_avg_pos = round(sum(r.get("positive", 0) for r in news_results) / len(news_results), 3)
        news_avg_neg = round(sum(r.get("negative", 0) for r in news_results) / len(news_results), 3)

        if p_ratio >= 0.5 and news_avg_neg > 0.55:
            divergence_flags.append(
                f"Market scepticism: management bullish (P_ratio={p_ratio}) "
                f"but news avg_negative={news_avg_neg}"
            )
        if n_ratio >= 0.5 and news_avg_pos > 0.60:
            divergence_flags.append(
                f"Market more optimistic than management: management cautious (N_ratio={n_ratio}) "
                f"but news avg_positive={news_avg_pos}"
            )

        concall_neg_words = {
            w for t in neg_themes for w in t.get("theme_name", "").lower().split()
        }
        for nr in news_results:
            if nr.get("negative", 0) > 0.60:
                nt = nr.get("theme_name", "")
                nt_words = set(nt.lower().split())
                if len(nt_words & concall_neg_words) <= 1:
                    divergence_flags.append(
                        f"Potential unacknowledged risk: '{nt}' "
                        f"(news negative={nr.get('negative')}) not reflected in concall negatives"
                    )
                    break

    overall_signal = (
        "divergent" if len(divergence_flags) >= 2
        else "partially_aligned" if len(divergence_flags) == 1
        else "aligned"
    )

    return json.dumps({
        "ticker": ticker,
        "period": f"{quarter} {fy}",
        "management_tone": {
            "label": mgmt_tone_label,
            "P_ratio": p_ratio,
            "N_ratio": n_ratio,
            "top_positive_themes": [t.get("theme_name") for t in pos_themes[:3]],
            "top_negative_themes": [t.get("theme_name") for t in neg_themes[:3]],
            "summary_excerpt": summaries[0].get("text", "")[:300] if summaries else None,
        },
        "news_sentiment": {
            "avg_positive": news_avg_pos,
            "avg_negative": news_avg_neg,
            "top_themes": [r.get("theme_name") for r in news_results[:5]],
        },
        "divergence": {
            "overall_signal": overall_signal,
            "flags": divergence_flags,
        },
    }, indent=2)


# ---------------------------------------------------------------------------
# Layer 2 — compare_peers
# ---------------------------------------------------------------------------


@mcp.tool()
def compare_peers(
    tickers: list[str],
    quarter: str,
    fy: str,
    depth: str = "deep",
    include_wtt: bool = True,
    include_news: bool = True,
    query: str = "sector themes risks opportunities management credibility outlook",
    top_k_per_company: int = 5,
) -> str:
    """Multi-company peer comparison at configurable depth.

    Replaces compare_companies, compare_peer_risk_and_sentiment,
    get_sector_thematic_pulse, and compare_sector_companies (4 tools → 1).

    depth="summary": per-ticker summary + top themes (light).
    depth="themes":  + risk/opportunity/analyst themes + sector-level aggregation.
    depth="deep":    + WTT credibility scorecard + management tone + news sentiment
                     + cross-company signals (credibility_ranking, common_risks).

    Layer 2 tool: fires 2-8 queries per ticker depending on depth.
    For 5 tickers at depth="deep" this is 40+ internal queries.

    Args:
        tickers: 2+ company tickers (e.g. ["DLF", "PRESTIGE", "GODREJPROP"]).
        quarter: Quarter (e.g. "Q3").
        fy: Fiscal year (e.g. "FY26").
        depth: "summary" | "themes" | "deep".
        include_wtt: Include WTT delivery scorecard (depth="deep" only).
        include_news: Include news sentiment (depth="deep" only).
        query: Thematic focus for retrieval. Default covers broad sector view.
        top_k_per_company: Results per company per category.

    Returns:
        JSON with period, companies (per-ticker data), and cross_company_signals
        (common_risks, common_opportunities, credibility_ranking, tone_ranking).
    """
    if not tickers or len(tickers) < 2:
        return json.dumps({"error": "Provide at least 2 tickers for peer comparison"})

    tickers_upper = [t.upper() for t in tickers]
    period_label = f"{quarter}{fy}"
    half_k = max(top_k_per_company // 2, 3)

    companies_data: list[dict] = []
    risk_theme_counts: dict[str, int] = {}
    opp_theme_counts: dict[str, int] = {}

    for ticker in tickers_upper:
        base = _build_filters(ticker=ticker, quarter=quarter, fy=fy)
        company: dict = {
            "ticker": ticker,
            "summary": None,
            "top_opportunities": [],
            "top_risks": [],
            "analyst_focus": [],
            "wtt_scorecard": None,
            "management_tone": None,
            "news_sentiment": None,
        }

        # 1. Summary (all depths)
        try:
            summaries = query_indexes(
                query, [S3_VECTOR_INDEX_SUMMARIES],
                {**base, "doc_type": "overall_summary"}, top_k=1
            )
            if summaries:
                company["summary"] = summaries[0].get("text", "")[:800]
        except Exception:
            pass

        if depth in ("themes", "deep"):
            # 2. Positive themes
            try:
                pos = query_indexes(query, [S3_VECTOR_INDEX_THEMES],
                                    {**base, "doc_type": "pos_theme"}, top_k=half_k)
                company["top_opportunities"] = [
                    {"theme_name": r.get("theme_name", ""), "text": r.get("text", "")[:300], "score": r.get("score", 0)}
                    for r in pos
                ]
                for r in pos:
                    tname = r.get("theme_name", "")
                    if tname:
                        opp_theme_counts[tname] = opp_theme_counts.get(tname, 0) + 1
            except Exception:
                pass

            # 3. Negative themes
            try:
                neg = query_indexes(query, [S3_VECTOR_INDEX_THEMES],
                                    {**base, "doc_type": "neg_theme"}, top_k=half_k)
                company["top_risks"] = [
                    {"theme_name": r.get("theme_name", ""), "text": r.get("text", "")[:300], "score": r.get("score", 0)}
                    for r in neg
                ]
                for r in neg:
                    tname = r.get("theme_name", "")
                    if tname:
                        risk_theme_counts[tname] = risk_theme_counts.get(tname, 0) + 1
            except Exception:
                pass

            # 4. Analyst Q&A clusters
            try:
                clusters = query_indexes(query, [S3_VECTOR_INDEX_THEMES],
                                         {**base, "doc_type": "cluster"}, top_k=half_k)
                company["analyst_focus"] = [
                    {"theme_name": r.get("theme_name", ""), "text": r.get("text", "")[:300], "score": r.get("score", 0)}
                    for r in clusters
                ]
            except Exception:
                pass

        if depth == "deep":
            # 5. WTT scorecard
            if include_wtt:
                try:
                    wtt_base = _build_filters(ticker=ticker, fy=fy)
                    met = query_indexes(query, [S3_VECTOR_INDEX_WTT],
                                        {**wtt_base, "doc_type": "cv_met"}, top_k=half_k)
                    missed = query_indexes(query, [S3_VECTOR_INDEX_WTT],
                                           {**wtt_base, "doc_type": "cv_missed"}, top_k=half_k)
                    total_wtt = len(met) + len(missed)
                    company["wtt_scorecard"] = {
                        "delivery_rate": round(len(met) / total_wtt, 2) if total_wtt > 0 else None,
                        "met_count": len(met),
                        "missed_count": len(missed),
                    }
                except Exception:
                    pass

            # 6. Management tone from E/P/N tags
            try:
                chunks = query_indexes(query, [S3_VECTOR_INDEX_CHUNKS],
                                       {**base, "doc_type": "child"}, top_k=top_k_per_company)
                tags = [r.get("tag", "") for r in chunks if r.get("tag") in ("E", "P", "N")]
                if tags:
                    e_ratio = round(tags.count("E") / len(tags), 2)
                    p_ratio = round(tags.count("P") / len(tags), 2)
                    n_ratio = round(tags.count("N") / len(tags), 2)
                    if e_ratio >= 0.4:
                        tone_label = "executing"
                    elif p_ratio >= 0.4:
                        tone_label = "planning"
                    elif e_ratio > p_ratio:
                        tone_label = "cautiously executing"
                    else:
                        tone_label = "neutral/factual"
                    company["management_tone"] = {
                        "E_ratio": e_ratio, "P_ratio": p_ratio, "N_ratio": n_ratio,
                        "label": tone_label,
                    }
            except Exception:
                pass

            # 7. News sentiment
            if include_news:
                try:
                    news_base = _build_filters(ticker=ticker)
                    news = query_indexes(query, [S3_VECTOR_INDEX_NEWS], news_base,
                                         top_k=half_k, bucket_name=S3_VECTOR_BUCKET_NEWS)
                    if news:
                        avg_pos = round(sum(r.get("positive", 0) for r in news) / len(news), 3)
                        avg_neg = round(sum(r.get("negative", 0) for r in news) / len(news), 3)
                        company["news_sentiment"] = {
                            "avg_positive": avg_pos,
                            "avg_negative": avg_neg,
                            "top_themes": [r.get("theme_name", "") for r in news[:3]],
                        }
                except Exception:
                    pass

        companies_data.append(company)

    # Cross-company signals (depth="themes" or "deep")
    n_companies = len(tickers_upper)
    threshold = max(2, n_companies // 2)
    common_risks = [
        t for t, c in sorted(risk_theme_counts.items(), key=lambda x: -x[1]) if c >= threshold
    ]
    common_opportunities = [
        t for t, c in sorted(opp_theme_counts.items(), key=lambda x: -x[1]) if c >= threshold
    ]

    credibility_ranking = sorted(
        [c for c in companies_data if c["wtt_scorecard"] and c["wtt_scorecard"]["delivery_rate"] is not None],
        key=lambda c: c["wtt_scorecard"]["delivery_rate"],
        reverse=True,
    )
    credibility_ranking_labels = [
        f"{c['ticker']} ({c['wtt_scorecard']['delivery_rate']})" for c in credibility_ranking
    ]

    tone_ranking = sorted(
        [c for c in companies_data if c["management_tone"]],
        key=lambda c: c["management_tone"]["E_ratio"],
        reverse=True,
    )
    tone_ranking_labels = [
        f"{c['ticker']} (E_ratio={c['management_tone']['E_ratio']}, {c['management_tone']['label']})"
        for c in tone_ranking
    ]

    return json.dumps({
        "period": period_label,
        "depth": depth,
        "companies": companies_data,
        "cross_company_signals": {
            "common_risks": common_risks,
            "common_opportunities": common_opportunities,
            "credibility_ranking": credibility_ranking_labels,
            "tone_ranking": tone_ranking_labels,
        },
    }, indent=2)


# ---------------------------------------------------------------------------
# Layer 2 — search_across_sources
# ---------------------------------------------------------------------------


@mcp.tool()
def search_across_sources(
    query: str,
    ticker: Optional[str] = None,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    quarters_back: Optional[int] = None,
    top_k: int = 5,
) -> str:
    """Universal semantic search across ALL data source indexes simultaneously.

    Replaces enrich_context_cross_index. Searches all concall indexes, WTT,
    PPT, and news in one call. Returns results grouped by source with a
    sources_with_results routing signal — tells the agent which domains to
    drill into with Layer 1 tools.

    When quarters_back is provided: discovers available quarters for the ticker
    and searches each quarter, returning results grouped BY QUARTER (chronological
    timeline). Use for entity persistence checks and multi-quarter analysis.

    Use this tool to:
      - Discover where an entity (project/product/segment) appears across sources.
      - Check if a risk or theme is present in multiple sources (concall + news + WTT).
      - Get a coverage overview before drilling into specific Layer 1 tools.

    Layer 2 tool: fires 7+ queries in parallel across all indexes.

    Args:
        query: Entity, concept, or topic to search for
               (e.g. "Dahlias ultra luxury project", "copper raw material risk").
        ticker: Optional ticker to scope the search.
        quarter: Optional quarter filter.
        fy: Optional fiscal year filter.
        quarters_back: When set, searches across the last N quarters and returns
                       results grouped by quarter (timeline view).
        top_k: Results per source per quarter. Default 5.

    Returns:
        Without quarters_back: {results_by_source, sources_with_results, total_results}
        With quarters_back: {timeline (per-quarter), quarters_covered, presence_summary}
    """
    base = _build_filters(ticker=ticker, quarter=quarter, fy=fy)
    news_base = _build_filters(ticker=ticker)

    if quarters_back is None:
        # Point-in-time search across all sources
        from concurrent.futures import ThreadPoolExecutor, as_completed

        def _search_source(args):
            name, indexes, filters, bucket = args
            try:
                return name, query_indexes(query, indexes, filters, top_k,
                                           bucket_name=bucket)
            except Exception:
                return name, []

        tasks = [
            ("concall_chunks",    [S3_VECTOR_INDEX_CHUNKS],    {**base, "doc_type": "child"},          None),
            ("concall_themes",    [S3_VECTOR_INDEX_THEMES],    base,                                    None),
            ("concall_summaries", [S3_VECTOR_INDEX_SUMMARIES], {**base, "doc_type": "overall_summary"}, None),
            ("wtt",               [S3_VECTOR_INDEX_WTT],       _build_filters(ticker=ticker),           None),
            ("ppt",               [S3_VECTOR_INDEX_PRESENTATION], _build_filters(ticker=ticker),        S3_VECTOR_BUCKET_PRESENTATION),
            ("news",              [S3_VECTOR_INDEX_NEWS],       news_base,                              S3_VECTOR_BUCKET_NEWS),
            ("broker",            [S3_VECTOR_INDEX_BROKER],    _build_filters(ticker=ticker),           S3_VECTOR_BUCKET_BROKER),
        ]

        results_by_source: dict[str, list] = {}
        with ThreadPoolExecutor(max_workers=len(tasks)) as pool:
            futures = {pool.submit(_search_source, t): t[0] for t in tasks}
            for future in as_completed(futures):
                name, results = future.result()
                if results:
                    results_by_source[name] = results

        sources_with_results = list(results_by_source.keys())
        total = sum(len(v) for v in results_by_source.values())

        return json.dumps({
            "query": query,
            "ticker": ticker,
            "results_by_source": results_by_source,
            "sources_with_results": sources_with_results,
            "total_results": total,
        }, indent=2)

    # Multi-quarter timeline mode
    runs = list_s3_runs(ticker=ticker)
    if not runs:
        return json.dumps({"error": f"No runs found for ticker {ticker}"}, indent=2)

    def _run_sort_key(r: dict) -> tuple:
        fy_num = int(r["fy"][2:]) if r["fy"].startswith("FY") else 0
        q_num = int(r["quarter"][1:]) if r["quarter"].startswith("Q") else 0
        return (fy_num, q_num)

    runs_sorted = sorted(runs, key=_run_sort_key, reverse=True)
    seen_periods: set[tuple] = set()
    unique_runs: list[dict] = []
    for r in runs_sorted:
        key = (r["quarter"], r["fy"])
        if key not in seen_periods:
            seen_periods.add(key)
            unique_runs.append(r)

    selected = list(reversed(unique_runs[:quarters_back]))
    quarters_covered = [f"{r['quarter']}{r['fy']}" for r in selected]
    timeline: dict[str, dict] = {}
    presence: dict[str, int] = {
        "quarters_with_concall": 0,
        "quarters_with_wtt": 0,
        "quarters_with_ppt": 0,
    }

    for run in selected:
        q_label = f"{run['quarter']}{run['fy']}"
        q_base = _build_filters(ticker=ticker, quarter=run["quarter"], fy=run["fy"])
        entry: dict = {}

        concall_results = query_indexes(query, ALL_INDEXES, q_base, top_k)
        if concall_results:
            entry["concall"] = concall_results
            presence["quarters_with_concall"] += 1

        wtt_results = query_indexes(query, [S3_VECTOR_INDEX_WTT],
                                    _build_filters(ticker=ticker), top_k)
        if wtt_results:
            entry["wtt"] = wtt_results[:top_k]
            presence["quarters_with_wtt"] += 1

        try:
            ppt_results = query_indexes(query, [S3_VECTOR_INDEX_PRESENTATION],
                                        _build_filters(ticker=ticker, quarter=run["quarter"], fy=run["fy"]),
                                        top_k, bucket_name=S3_VECTOR_BUCKET_PRESENTATION)
            if ppt_results:
                entry["ppt"] = ppt_results
                presence["quarters_with_ppt"] += 1
        except Exception:
            pass

        timeline[q_label] = entry

    return json.dumps({
        "query": query,
        "ticker": ticker,
        "quarters_covered": quarters_covered,
        "timeline": timeline,
        "presence_summary": presence,
    }, indent=2)


# ---------------------------------------------------------------------------
# Layer 2 — track_over_time
# ---------------------------------------------------------------------------


@mcp.tool()
def track_over_time(
    query: str,
    ticker: str,
    fy: Optional[str] = None,
    quarters_back: int = 6,
    sources: Optional[list[str]] = None,
    top_k: int = 5,
) -> str:
    """Track how a topic, entity, or commitment has evolved across multiple quarters.

    Replaces track_guidance_evolution and enrich_context_historical.

    Unlike search_across_sources (which groups by source), this tool groups
    results BY QUARTER — showing the chronological evolution of a topic.
    Essential for: entity timelines, risk persistence, guidance evolution,
    commitment tracking.

    sources options: "concall", "wtt", "ppt", "news", "broker". Default: ["concall"].
    Use ["concall","wtt"] for credibility tracking.
    Use ["concall","wtt","ppt"] for entity deep-dives with PPT data.
    Use ["broker"] or ["concall","broker"] to track how broker thesis/TP evolved over quarters.

    Persistence signals: topics appearing in ≥3 quarters are flagged.
    Trajectory: "escalating" | "stable" | "resolving" | "new" based on
    whether results appear more in recent vs early quarters.

    Layer 2 tool: requires list_s3_runs() for quarter discovery + N queries
    per quarter per source. For 6 quarters × 2 sources = 12+ internal queries.

    Args:
        query: Topic/entity/commitment to track (e.g. "Dahlias project launch",
               "gross debt reduction", "copper cost headwind").
        ticker: Stock ticker. Required.
        fy: Optional fiscal year scope.
        quarters_back: How many quarters of history. Default 6.
        sources: Which domains to track. Default: ["concall"].
        top_k: Results per quarter per source.

    Returns:
        JSON with quarters_covered, by_quarter results (oldest first),
        trajectory label, and persistence_signals (topics in ≥3 quarters).
    """
    if sources is None:
        sources = ["concall"]

    runs = list_s3_runs(ticker=ticker)
    if not runs:
        return json.dumps({"error": f"No runs found for ticker {ticker}"}, indent=2)

    def _run_sort_key(r: dict) -> tuple:
        fy_num = int(r["fy"][2:]) if r["fy"].startswith("FY") else 0
        q_num = int(r["quarter"][1:]) if r["quarter"].startswith("Q") else 0
        return (fy_num, q_num)

    runs_sorted = sorted(runs, key=_run_sort_key, reverse=True)
    if fy:
        runs_sorted = [r for r in runs_sorted if r["fy"] == fy]

    seen_periods: set[tuple] = set()
    unique_runs: list[dict] = []
    for r in runs_sorted:
        key = (r["quarter"], r["fy"])
        if key not in seen_periods:
            seen_periods.add(key)
            unique_runs.append(r)

    selected = list(reversed(unique_runs[:quarters_back]))
    quarters_covered = [f"{r['quarter']}{r['fy']}" for r in selected]

    by_quarter: dict[str, dict] = {}
    theme_quarter_hits: dict[str, int] = {}

    for run in selected:
        q_label = f"{run['quarter']}{run['fy']}"
        q_base = _build_filters(ticker=ticker, quarter=run["quarter"], fy=run["fy"])
        entry: dict = {}

        if "concall" in sources:
            try:
                concall = query_indexes(query, ALL_INDEXES, q_base, top_k)
                if concall:
                    entry["concall"] = concall
                    for item in concall:
                        tn = item.get("theme_name", "")
                        if tn:
                            theme_quarter_hits[tn] = theme_quarter_hits.get(tn, 0) + 1
            except Exception:
                pass

        if "wtt" in sources:
            try:
                wtt_base = _build_filters(ticker=ticker)
                wtt = query_indexes(query, [S3_VECTOR_INDEX_WTT], wtt_base, top_k)
                if wtt:
                    entry["wtt"] = wtt
            except Exception:
                pass

        if "ppt" in sources:
            try:
                ppt_base = _build_filters(ticker=ticker, quarter=run["quarter"], fy=run["fy"])
                ppt = query_indexes(query, [S3_VECTOR_INDEX_PRESENTATION], ppt_base, top_k,
                                    bucket_name=S3_VECTOR_BUCKET_PRESENTATION)
                for r in ppt:
                    if isinstance(r.get("tables"), str):
                        try:
                            r["tables"] = json.loads(r["tables"])
                        except (json.JSONDecodeError, ValueError):
                            pass
                if ppt:
                    entry["ppt"] = ppt
            except Exception:
                pass

        if "news" in sources:
            try:
                news_base = _build_filters(ticker=ticker)
                news = query_indexes(query, [S3_VECTOR_INDEX_NEWS], news_base, top_k,
                                     bucket_name=S3_VECTOR_BUCKET_NEWS)
                if news:
                    entry["news"] = news
            except Exception:
                pass

        if "broker" in sources:
            try:
                broker_base = _build_filters(
                    ticker=ticker, quarter=run["quarter"], fy=run["fy"],
                )
                broker = query_indexes(query, [S3_VECTOR_INDEX_BROKER], broker_base, top_k,
                                       bucket_name=S3_VECTOR_BUCKET_BROKER)
                if broker:
                    entry["broker"] = broker
            except Exception:
                pass

        by_quarter[q_label] = entry

    # Persistence signals: themes in ≥3 quarters
    persistence_signals = [
        t for t, c in sorted(theme_quarter_hits.items(), key=lambda x: -x[1]) if c >= 3
    ]

    # Trajectory based on first half vs second half quarter sets
    mid = len(selected) // 2
    early_quarters = set(f"{r['quarter']}{r['fy']}" for r in selected[:mid]) if mid > 0 else set()
    recent_quarters = set(f"{r['quarter']}{r['fy']}" for r in selected[mid:]) if mid > 0 else set(quarters_covered)

    early_themes = set()
    recent_themes = set()
    for q_label, entry in by_quarter.items():
        theme_set = set()
        for source_results in entry.values():
            for item in (source_results if isinstance(source_results, list) else []):
                tn = item.get("theme_name", "")
                if tn:
                    theme_set.add(tn)
        if q_label in early_quarters:
            early_themes |= theme_set
        elif q_label in recent_quarters:
            recent_themes |= theme_set

    only_recent = recent_themes - early_themes
    only_early = early_themes - recent_themes
    in_both = early_themes & recent_themes

    if only_recent and not only_early:
        trajectory = "escalating"
    elif only_early and not only_recent:
        trajectory = "resolving"
    elif in_both:
        trajectory = "stable"
    else:
        trajectory = "new"

    return json.dumps({
        "query": query,
        "ticker": ticker,
        "quarters_covered": quarters_covered,
        "by_quarter": by_quarter,
        "trajectory": trajectory,
        "persistence_signals": persistence_signals,
    }, indent=2)
