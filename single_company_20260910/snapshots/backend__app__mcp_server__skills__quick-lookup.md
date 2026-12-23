---
name: quick-lookup
description: Simple factual queries and data discovery — max 2 tool calls.
---

Simple factual queries and data discovery — max 2 tool calls.

`$ARGUMENTS` = Query text or `<TICKER> [<QUARTER>] [<FY>]`. Required.

---

## Period resolution — do this BEFORE picking a tool

**If the query specifies a period** (e.g. "Q3FY26", "last quarter", "Q2"): use that exact `quarter` + `fy`.

**If NO period is specified** (user says "latest" or implies current):
1. Call `discover_data {"ticker":"X"}` first — read the last entry in the returned list to get the latest available `quarter` + `fy` for that ticker.
2. Use those values in the subsequent tool call.
3. This discover_data call counts as call 1 of your 2-call budget. Skip it only when the user explicitly named a period.

**For broker queries with no period**: skip discover_data — use `since_date` = 3 months before today instead (broker index uses `date_of_recommendation_ts`, not `broadcast_date_ts`). Compute this from the current date at query time — do not hardcode a fixed date.

---

## Routing

| Query type | Tool to call |
|------------|-------------|
| "What quarters available for X?" | `discover_data {"ticker": "X"}` |
| "Summarise X [period]" | `get_earnings_data {"ticker":"X","quarter":"<Q>","fy":"<FY>","content":["summary"]}` |
| "Top positive themes for X [period]" | `get_earnings_data {"ticker":"X","quarter":"<Q>","fy":"<FY>","content":["themes_positive"]}` |
| "Top negative/risk themes for X [period]" | `get_earnings_data {"ticker":"X","quarter":"<Q>","fy":"<FY>","content":["themes_negative"]}` |
| "What did management say about Y" | `get_earnings_data {"query":"Y","ticker":"X","quarter":"<Q>","fy":"<FY>"}` |
| "What do brokers say about Y for X? / Is X's Y sustainable according to brokers? / Broker view on X's Y" — specific metric/topic + broker signal, NOT full consensus/TP/rating | `get_broker_data {"query":"<topic Y>","ticker":"X","since_date":"<6-months-ago>","top_k":5}` — SEARCH MODE. Answer in 3-5 sentences citing broker names. |
| "What are the risks for X?" | `get_earnings_data {"ticker":"X","quarter":"<Q>","fy":"<FY>","content":["themes_negative","evidence"]}` |
| "Revenue breakdown / segment split [period]" | `get_presentation_data {"query":"segment revenue breakdown geography mix","ticker":"X","quarter":"<Q>","fy":"<FY>"}` |
| "Revenue / segment mix across N quarters" | `track_over_time {"query":"product segment revenue breakdown geography split","ticker":"X","quarters_back":N,"sources":["ppt","concall"]}` |
| "Capacity / utilisation / volumes for X" | `get_presentation_data {"query":"capacity utilisation volumes","ticker":"X","quarter":"<Q>","fy":"<FY>"}` |
| "Specific metric for X in QnFYxx" | `get_earnings_data {"query":"<metric>","ticker":"X","quarter":"<Q>","fy":"<FY>","content":["evidence"]}` |
| Single word / ticker only | Resolve latest period via discover_data first, then `get_earnings_data {"ticker":"X","quarter":"<Q>","fy":"<FY>","content":["summary"]}` |
| "Find mentions of entity Z" | `search_across_sources {"query":"Z","ticker":"X"}` |
| "All news for X" / "Every WTT entry for X FY26" / "All PPT slides for X Q3FY26" / "Complete list of broker reports for X" — exhaustive listing, no semantic ranking needed | `filter_vectors {"source":"<news\|concall\|ppt\|broker>","ticker":"X","fy":"<FY>","quarter":"<Q>"}` |
| "Health check" / "Is system ready?" | `health_check {}` |

> **Multi-quarter tip:** `track_over_time` counts as 1 tool call. For any factual question spanning multiple quarters (revenue trend, segment mix over time), use it instead of N separate calls. Set `quarters_back` to the number the user specifies.

## Rules

- Maximum 2 tool calls total
- If the first result answers the question, stop — do NOT make a second call
- If question is ambiguous, default to `get_earnings_data` with `content=["summary"]`
- Never call complex skills (company-brief, credibility-audit, financial-deep-dive) for simple factual questions
- For product mix, management, or subsidiaries: use `company-profile` skill instead
- **Semantic vs exhaustive:** use semantic tools (`get_earnings_data`, `get_news_data`, etc.) when relevance matters; use `filter_vectors` when the query says "all", "every", or "complete list" and you need exhaustive coverage over relevance ranking

## Output Format

2-5 sentences max, or a bullet list for theme enumeration.

Always cite: `[TICKER | QnFYxx | doc_type]`

Examples:
- "TATASTEEL has data for Q1FY25, Q2FY25, Q3FY25, Q4FY25, Q1FY26, Q2FY26. [discover_data]"
- "HDFCBANK Q3FY26 summary: Revenue grew 12% YoY... [HDFCBANK | Q3FY26 | overall_summary]"
- "Top positive themes for POLYCAB Q3FY26: (1) Export Revenue Growth (child_count: 14), (2) Project Spring Execution (child_count: 11), (3) Retail Distribution Expansion (child_count: 9). [POLYCAB | Q3FY26 | pos_theme]"
