"""Apply the reviewed source-retrieval replacement without touching other tools."""
import ast
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
path=ROOT/'backend/app/mcp_server/server.py'

RAW='''def get_raw_document(
    ticker: str,
    quarter: str,
    fy: str,
    source: str,
    section: Optional[str] = None,
) -> str:
    """Compatibility entry point for direct S3 source retrieval, without vector search.

    Prefer get_source_data for provenance and per-file coverage. Concall sections:
    themes, chunks, actions, wtt/credibility. PPT sections: tables, financial_data,
    or page N. Unsupported sections return an explicit error. These are processed
    pipeline documents, not original PDF bytes.
    """
    src = source.lower()
    section = section.lower().strip() if section else None
    facets = {
        "themes": ["positive", "negative", "clusters"],
        "chunks": ["evidence"], "actions": ["plan", "exec"],
        "wtt": ["wtt"], "credibility": ["wtt"],
    }
    if src == "concall" and section and section not in facets:
        return json.dumps({"error": "Unsupported concall section.", "status": "invalid_request"})
    if src == "broker" and section:
        return json.dumps({"error": "Broker section filtering is unsupported; use get_source_data.", "status": "invalid_request"})
    data = json.loads(get_source_data(
        source=src, ticker=ticker, quarter=quarter, fy=fy,
        facets=facets.get(section) if section else (
            ["summary", "positive", "negative", "clusters", "plan", "exec", "wtt", "evidence"]
            if src == "concall" else None),
        include_document=src == "broker",
    ))
    if data.get("error") or data.get("status") in ("error", "partial", "not_available"):
        return json.dumps(data, indent=2)
    if src == "ppt":
        presentation = data["presentation"]
        if not section:
            return json.dumps(presentation, indent=2)
        if section == "tables":
            selected = {key: page["tables"] for key, page in presentation.items()
                        if isinstance(page, dict) and page.get("tables")}
        elif section == "financial_data":
            selected = {key: page for key, page in presentation.items()
                        if isinstance(page, dict) and page.get("slide_type") == "financial_data"}
        elif section.startswith("page ") and section[5:].isdigit():
            selected = presentation.get(f"page {int(section[5:])}", {"error": "Page not found."})
        else:
            selected = {"error": "Unsupported PPT section.", "status": "invalid_request"}
        return json.dumps(selected, indent=2)
    if src == "broker":
        documents = [report["document"] for report in data.get("reports", [])]
        return json.dumps(documents[0] if len(documents) == 1 else documents, indent=2)
    return json.dumps(data, indent=2)
'''

SOURCE='''def get_source_data(
    source: str,
    ticker: str,
    quarter: Optional[str] = None,
    fy: Optional[str] = None,
    facets: Optional[list[str]] = None,
    source_key: Optional[str] = None,
    run_name: Optional[str] = None,
    include_document: bool = False,
) -> str:
    """Read a company's processed source files directly from ordinary S3, bypassing vectors.

    Requires quarter Q1-Q4 and fiscal year FYxx. For complex single-company analysis
    prefer this to top-k semantic retrieval. These are pipeline JSON/text outputs;
    source retrieval cannot recover content omitted by extraction.

    source='concall': facets summary, positive, negative, clusters, plan, exec, wtt,
    evidence. Defaults to summary/positive/negative/clusters; evidence requests the
    full Main chunk array. run_name selects a run when multiple runs share a period.
    source='ppt': returns all extracted pages/tables/charts from one presentation.
    source_key selects a file when multiple presentations share a period.
    source='broker': dated structured fields from each matching report. Set
    include_document=true for complete processed report JSON, including fields
    omitted by the compact view. source_key optionally selects one report.

    Returns source keys, format, per-file availability and status. Missing data,
    read failures and ambiguous document selection are explicit; never imply that
    discovery alone establishes complete document coverage.
    """
    src, tkr = source.lower(), ticker.upper()
    quarter, fy = (quarter or "").upper(), (fy or "").upper()
    if src not in ("concall", "ppt", "broker"):
        return json.dumps({"error": "Use source concall, ppt, or broker.", "status": "invalid_request"})
    if quarter not in ("Q1", "Q2", "Q3", "Q4") or len(fy) != 4 or not fy.startswith("FY") or not fy[2:].isdigit():
        return json.dumps({"error": "quarter Q1-Q4 and fy FYxx are required.", "status": "invalid_request"})
    if (src != "concall" and (facets or run_name)) or (src == "concall" and source_key):
        return json.dumps({"error": "Use facets/run_name for concall; source_key for PPT/broker.", "status": "invalid_request"})
    period = f"{quarter}{fy}"
    result = {"ticker": tkr, "period": period, "source": src,
              "mode": "raw_files", "document_format": "processed_json_or_text",
              "source_bucket": S3_SOURCE_BUCKET, "source_keys": [], "availability": {}}

    def read(key: str, text_file: bool = False):
        result["source_keys"].append(key)
        try:
            value = (get_s3_text if text_file else get_s3_object)(S3_SOURCE_BUCKET, key)
            state = "missing" if value is None else "empty" if not value else "available"
            result["availability"][key] = {"status": state}
            return value
        except Exception as exc:
            result["availability"][key] = {"status": "error", "error": str(exc)}
            return None

    def finish():
        states = [v["status"] for v in result["availability"].values()]
        available = states.count("available")
        result["status"] = ("partial" if available and any(s in ("missing", "error", "invalid") for s in states)
                            else "ok" if available else "error" if "error" in states else "not_available")
        result["source_complete"] = bool(states) and all(s in ("available", "empty") for s in states)
        return json.dumps(result, indent=2)

    try:
        if src == "concall":
            selected_facets = [f.lower() for f in (facets if facets is not None else _CONCALL_DEFAULT_FACETS)]
            allowed = {"summary", "positive", "negative", "clusters", "plan", "exec", "wtt", "evidence"}
            if not selected_facets or set(selected_facets) - allowed:
                return json.dumps({"error": "Unknown or empty concall facets.", "allowed_facets": sorted(allowed), "status": "invalid_request"})
            runs = list_s3_runs(tkr)
            matches = [r for r in runs if r["quarter"] == quarter and r["fy"] == fy]
            if run_name:
                matches = [r for r in matches if r["run_name"] == run_name]
            if len(matches) != 1:
                return json.dumps({"error": "No matching concall run." if not matches else "Multiple runs; specify run_name.",
                                   "status": "not_available" if not matches else "ambiguous",
                                   "available_runs": [r["run_name"] for r in matches],
                                   "available_quarters": sorted({f"{r['quarter']}{r['fy']}" for r in runs})})
            selected_run = matches[0]["run_name"]
            base = f"{S3_SOURCE_PREFIX}/{tkr}/{period}/"
            result["run_name"] = selected_run
            metadata = read(f"{base}TTMetaData_{selected_run}.json")
            if isinstance(metadata, dict):
                result["broadcast_date"] = metadata.get("broadcast_time")
            files = {"summary": ("OverallSummary", "txt", "summary"),
                     "positive": ("Pos", "json", "positive_themes"),
                     "negative": ("Neg", "json", "negative_themes"),
                     "clusters": ("Clusters", "json", "analyst_clusters"),
                     "plan": ("Plan", "json", "planned_actions"),
                     "exec": ("Exec", "json", "executed_actions"),
                     "wtt": ("WTT", "json", "wtt"),
                     "evidence": ("Main", "json", "evidence")}
            for facet in dict.fromkeys(selected_facets):
                prefix, extension, output = files[facet]
                key = f"{base}{prefix}_{selected_run}.{extension}"
                raw = read(key, extension == "txt")
                if raw is None:
                    result[output] = None
                    continue
                expected_type = str if facet == "summary" else dict if facet in ("plan", "exec", "wtt") else list
                if not isinstance(raw, expected_type):
                    result["availability"][key] = {"status": "invalid", "error": f"Expected {expected_type.__name__}."}
                    result[output] = None
                elif facet in ("positive", "negative", "clusters"):
                    result[output] = [{"name" if facet != "clusters" else "theme_name": item.get("Name") or item.get("name") or item.get("theme_name"),
                                      "details": item.get("Details") or item.get("details"),
                                      **({"sentiment": facet} if facet != "clusters" else {})}
                                     for item in raw if isinstance(item, dict)]
                elif facet in ("plan", "exec"):
                    result[output] = raw.get(output, [])
                else:
                    result[output] = raw
            return finish()

        prefix = f"{S3_SOURCE_PREFIX_PPT if src == 'ppt' else S3_SOURCE_PREFIX_BROKER}/{tkr}/{period}/"
        keys = sorted(k for k in list_s3_prefix(S3_SOURCE_BUCKET, prefix)
                      if k.split("/")[-1].startswith("PPT_" if src == "ppt" else "Main_") and k.endswith(".json"))
        if source_key:
            if source_key not in keys:
                return json.dumps({"error": "source_key is not a matching company-period document.", "status": "invalid_request"})
            keys = [source_key]
        if not keys:
            return json.dumps({**result, "error": f"No {src.upper()} found for {tkr} {period}", "status": "not_available"})
        if src == "ppt":
            if len(keys) > 1:
                return json.dumps({**result, "error": "Multiple presentations; specify source_key.", "status": "ambiguous", "available_source_keys": keys})
            doc = read(keys[0])
            if isinstance(doc, dict):
                result["presentation"] = doc
            elif doc is not None:
                result["availability"][keys[0]] = {"status": "invalid", "error": "Expected a page-keyed object."}
            return finish()

        reports = []
        for key in keys:
            doc = read(key)
            if not isinstance(doc, dict):
                if doc is not None:
                    result["availability"][key] = {"status": "invalid", "error": "Expected report object."}
                continue
            companies = [co for co in (doc.get("companies") or []) if isinstance(co, dict)]
            matches = [co for co in companies if str(co.get("ticker") or "").upper().split(":")[-1].split(".")[0] == tkr]
            if len(matches) != 1:
                result["availability"][key] = {"status": "invalid", "error": "No unique company ticker match in report; do not use the first company implicitly."}
                continue
            co = matches[0]
            report = {"source_key": key, "broker_name": doc.get("broker_name"),
                      "analyst_names": doc.get("analyst_names"), "date_of_recommendation": doc.get("date_of_recommendation"),
                      **{field: co.get(field) for field in ("ticker", "company_name", "rating", "target_price", "target_price_currency", "previous_target_price", "current_market_price", "price_movement_potential", "investment_hypothesis", "risk_factors", "catalysts")},
                      "page_themes": doc.get("page_themes") or []}
            if include_document:
                report["document"] = doc
            reports.append(report)
        result.update(count=len(reports), reports=reports)
        return finish()
    except Exception as exc:
        return json.dumps({**result, "status": "error", "error": str(exc)}, indent=2)
'''

text=path.read_text(encoding='utf-8')
for name,replacement in [('get_source_data',SOURCE),('get_raw_document',RAW)]:
    node=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name==name)
    lines=text.splitlines(keepends=True)
    text=''.join(lines[:node.lineno-1])+replacement+'\n'+''.join(lines[node.end_lineno:])
ast.parse(text)
path.write_text(text,encoding='utf-8')
print('Updated source retrieval and compatibility entry point.')
