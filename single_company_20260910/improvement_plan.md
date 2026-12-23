# Recommended changes and acceptance tests

This is a review plan. Application code, deployment, data indexes and prompts have not been changed. Owners below identify the responsible layer/repository, not assigned people. Priorities express dependency and analyst impact; they are not delivery estimates.

## Priority 0: make existing answers trustworthy and executable

### 1. Repair the deployed source and SQL contracts

**Evidence:** Financial cases repeatedly receive `NoSuchBucket` from raw PPT retrieval. Credibility cases cannot open the raw concall key. Fundamentals/shareholding fail on `rebal_data_dump_merged`; liquidity fails on `raw_turnover_mean_scaled_in_cr`. Healthy preflights coexist with these errors. See case traces and `tool_summary.csv`.

**Change:** In `wm-finlensAI`, resolve original documents through a source manifest containing exact bucket, object key, document ID, company, period and publication time. Keep ordinary S3 storage separate from S3 Vector bucket identifiers. Replace fuzzy filename matching and the concall key missing the quarter directory. Reconcile SQL queries with the deployed schemas/views and deployment migrations. Consider completing and deploying the local `get_source_data` path, then point playbooks to the verified interface; avoid maintaining two competing raw-document contracts.

**Why:** Narrative fallback cannot produce the tables required for an analyst's cash-flow, leverage and profit reconciliation. Missing objects and incompatible SQL are upstream of model quality.

**Acceptance:** For each test company's indexed Q1/Q4 document, an exact source read either returns the correct document with checksum/period or a typed, verified absence. No `NoSuchBucket` or undefined SQL relation/column. A readiness probe exercises each source/table/view rather than only connection health. Smoke tests run against the deployed endpoint after release.

### 2. Create a shared, versioned metadata contract

**Evidence:** Static writer/reader mismatch: `wm-s3Vector/ppt/vector_utils.py:173` writes slide classification to `doc_type` and singular `heading`; plural `headings` is nonfilterable JSON. MCP `server.py:1320` recommends `slide_type` and exact plural `headings`. Recent sample PPT searches, including a broad search, return no rows; this establishes missing usable retrieval, not by itself which ingestion/filter defect caused it. Live factor responses include bucket 5 while playbooks describe 0–4. Upstream tag documentation itself has conflicting legacy/current sections.

**Change:** Define authoritative schemas for each index and SQL response: names, types, enums, filterability, unit, scale direction, null semantics and schema version. Make writers, readers, tool descriptions and skill examples consume or validate against them. Preserve document identity in vector keys so two presentations for the same company/period/page cannot overwrite one another. Reindex or migrate deliberately where index metadata settings are immutable.

**Why:** A semantically good query still fails when a filter names the wrong field. A correct number still misleads when its scale is interpreted incorrectly.

**Acceptance:** Round-trip fixtures from each pipeline are queryable through its deployed tool with every supported filter. Bucket 5 and unknown output categories survive intact with an explicit scale. Two same-quarter presentations retain distinct pages and citations. Contract tests reject unsupported filters/mode inputs instead of silently returning apparently valid emptiness or selecting a different backend. In ACUTAAS_05 the responder requested undocumented `mode="sql"` instead of `mode="filter"`; an input enum should reject that mistake, not fall through to search.

### 3. Stop presenting sampled WTT examples as a delivery rate

**Evidence:** Static `server.py:894` separately retrieves capped `cv_met` and `cv_missed`, then divides returned counts. Upstream `wm-aiConcall/wtt/prompts.py:196` asks for 3–5 selected examples in each list. The earlier synthetic 80-met/20-missed exercise yielded a misleading 50% under equal caps. The live random-company cases frequently have zero WTT coverage; they do not empirically establish the nonzero-denominator bug's frequency.

**Change:** Build a commitment ledger with stable commitment IDs, original statement/date, metric/unit, deadline, status, assessment-as-of and outcome source. Keep open/not-due, met, missed, partly met, withdrawn and unassessable distinct. Reassess open commitments when a new call or relevant filing arrives, while preserving prior as-of versions; INDUSTOWER's older rows with zero future calls should not masquerade as a current assessment. Compute aggregates over eligible unique commitments, not retrieved summaries; disclose denominator and coverage. Treat qualitative selected examples as examples until the ledger exists.

**Why:** An apparent precision such as 0.50 can be driven by retrieval limits and editorial selection instead of management performance.

**Acceptance:** Rates are invariant to query wording and `top_k`; duplicate excerpts do not change counts; future/not-due commitments are excluded from delivered/missed denominators; zero coverage returns unknown. Historical as-of evaluations cannot use later outcome evidence.

### 4. Correct analytical semantics before retaining verdicts

**Evidence:** `analyze_divergence` derives bullish/cautious tone from P/N action tags (`server.py:2697`), although current upstream meanings are Planned/N/A. Empty flags default to aligned. Consistency scores are upstream 0–10, high indicating stronger consistency, while company-brief flags greater than 0.7 red. Smart-money says growing AUM equals net inflows and stock accumulation. The live answers often resisted these instructions; that does not repair the product.

**Change:** Separate action status, sentiment and evidence quality. Use documented sentiment fields or an evidence-backed classification for tone. Match management and news on company, topic and publication window; return unknown when either side is missing. Correct consistency scale/direction. Derive flows from fund subscriptions/redemptions and stock transactions or share-count changes, controlling for price/corporate actions; label AUM change only as AUM change.

**Why:** These errors can reverse the meaning of valid source data and generate persuasive, incorrect investment judgments.

**Acceptance:** Planned bearish statements are not automatically bullish; N/A boilerplate is not caution; missing news cannot produce verified alignment; high consistency is not red solely because it exceeds 0.7. A fund's AUM increasing solely from price appreciation does not imply net inflow or stock buying.

### 5. Distinguish service failure, source absence and unsupported query

**Evidence:** Many requests hit approximately 60-second read timeouts, including after reduced per-responder concurrency. Some retries recover quickly. Errors can arrive inside successful process exits. Empty rows are common and often lack coverage information.

**Change:** Return structured statuses (`ok`, `partial`, `no_data`, `not_indexed`, `unsupported`, `timeout`, `backend_error`) with source-level diagnostics, retryability, request ID and coverage metadata. Give composite tools per-source time budgets and partial results. Measure server-side queue/query latency, bound concurrency and add cancellation, caching and limited backoff. Define separate connection liveness and capability readiness.

**Why:** A timeout is not evidence that the company has no data; a healthy SQL connection is not proof a query can run. Large composite calls currently make a useful analyst note vulnerable to one slow dependency.

**Acceptance:** No timeout is translated to no-data; independent successful source results survive another source's failure. A sequential benchmark and a separately controlled concurrency benchmark report p50/p95/error rate. Agree an analyst latency SLO before tuning; do not infer the production capacity limit from this exploratory run.

## Priority 1: retrieve complete, current evidence and calculate consistently

### 6. Add a document/coverage catalog and deterministic listing

**Change:** Extend discovery to report company aliases, document IDs/types/periods, publication dates, source/index state, last successful ingest, counts and known gaps. Add a paginated list/read path for exhaustive requests; return `returned_count`, `total_matching` when actually known, `has_more`, cursor and truncation status. A fixed-vector/top-k search must not advertise exhaustive enumeration.

**Why/evidence:** The 12-company sample was selected on recent concalls, yet usable PPT/WTT/broker coverage was uneven. ACUTAAS/INDUSTOWER exhaustive-news cases expose the difference between a retrieved subset and a complete event history. The upstream README documents scheduling/freshness gaps and a recent news catch-up.

**Owner:** `wm-s3Vector` ingestion manifest/scheduler, source pipelines, `wm-finlensAI` discovery/listing.

**Acceptance:** Source-object and vector/SQL counts reconcile for a known interval; pagination returns all IDs once; an empty result carries a verified coverage watermark or explicitly unknown completeness. Alias changes such as company renaming do not silently split coverage.

### 7. Enforce publication time and financial period separately

**Change:** Use a common request context: `as_of`, publication-window start/end, fiscal period and timezone. Apply it consistently to all sources, all content facets, timeline and derived tools. Preserve original statement time, financial period end, ingestion time and later assessment time as distinct fields. Use inclusive calendar-day semantics in IST at the boundary.

**Why/evidence:** Cross-source search returns out-of-window documents; divergence omits dated source evidence; a recent document may quote old annual figures, which are valid comparators but not current-quarter results. Static review found date-field and timezone mismatches and ticker-only historical filters in some source paths.

**Acceptance:** Historical as-of tests never use future news, outcomes or revisions; March 10 and September 10 IST boundary fixtures behave correctly; a FY26 annual figure quoted in July remains labeled FY26. Every derived conclusion lists its actual evidence date range.

### 8. Add a normalized financial fact layer with source drill-down

**Change:** Expose `get_financial_series` (or equivalent expansion of existing tools) backed by typed facts: metric, value, currency/scale, period start/end, quarter/YTD/annual, actual/estimate, consolidated/standalone/segment, reported/adjusted, restatement/version and exact source cell/page. Add deterministic calculations and reconciliations for margins, growth, CFO/FCF, net debt and earnings bridges. Keep original tables available for audit.

**Why/evidence:** Financial cases recover useful facts but leave cash flow, segment totals and basis unresolved. FSL mixes rounded PAT amounts and an exact exceptional charge; AUTOAXLES exposes revenue versus total income and PAT versus comprehensive income ambiguity; SHILPAMED has different revenue amounts across source types. Such issues cannot be solved reliably by embedding more prose.

**Owner:** Original document extraction (`wm-quaterly-ppt`, concall/broker and relevant annual-report pipelines), normalized store, MCP calculators.

**Acceptance:** Metric tests reconcile independently verified tables with declared rounding tolerances. EBIT is not EBITDA, net cash is not CFO, order book is not revenue and management-adjusted ratios are not reported statements. Contradictory facts remain separately attributed until resolved; missing values never become zero.

### 9. Deduplicate events and rebuild broker consensus

**Change:** Give news canonical event IDs, original publication links, issuer/source category and event versus sentiment tags. Deduplicate before ranking or aggregate sentiment. For brokers, select the latest eligible recommendation per normalized broker identity and as-of, retain revision history, separate recommendations from catalyst/risk chunks, and expose timestamped current price and target horizon. Provide numerical estimate tables, not just TP narrative.

**Why/evidence:** PCBL and FSL news contain duplicate event themes. PCBL's tool TP mean of 324 pools superseded reports; latest-per-house mean is 351 in that case. WELCORP's pooled mean is 1,765 versus 1,842 for the latest two houses. ACUTAAS has only one returned house, which is not broad consensus. Broker narratives can contradict numerical recommendation fields.

**Acceptance:** Re-ingesting the same event/report leaves aggregates unchanged. Historical revisions are separately visible. One broker with three dated reports contributes one observation to current consensus. Historical CMP is never used as current upside, and rating change remains distinct from target-price change.

### 10. Make entity tracking measure transitions

**Change:** Resolve company/project/product aliases, associate each claim with a project stage and preserve capacity scope. Track announced, engineering complete, mechanically complete, commissioned, validated, first supply, utilization and revenue separately. Compute chronology/persistence from eligible unique evidence and classify trajectory from actual progression, not just number of repeated theme labels. Count distinct underlying claims and independent sources; `child_count` or several paraphrases of one statement is not independently corroborated evidence strength.

**Why/evidence:** PCBL has a useful April-plan → June-news → August confirmation sequence, yet the timeline says new. FREDUN soft launch differs from full platform rollout. ACUTAAS's 2,000/4,000-tonne references need scope reconciliation; Indichem R&D commissioning differs from plant commercialization. A lack of a later retrieved mention is not a proven abandonment.

**Acceptance:** Same project aliases join correctly without merging different facilities; dated evidence in two quarters cannot be labeled newly introduced solely because names differ. Stage-specific units reconcile. A later claim is marked verified only when the relevant outcome evidence is present.

### 11. Use true event time for price reaction

**Change:** Resolve the actual exchange result/announcement timestamp, pre/post-market timing, trading calendar, benchmark and corporate-action-adjusted price/total-return series. Offer clearly defined windows (for example prior close to first post-announcement close and five trading sessions). Distinguish coincident news from causal explanations.

**Why/evidence:** The reaction skill can substitute concall broadcast date or quarter end for results date. PCBL's price tool timed out, and the supplied date alone cannot define an earnings event. Neither calendar days nor an unverified call timestamp establish an event-study window.

**Acceptance:** After-market, holiday, split/dividend and delayed-concall fixtures use the correct trading sessions. Stock and benchmark returns share the same window/basis. Missing event time produces an explicit incomplete result, not an invented reaction calculation.

## Priority 2: improve /ask behavior after the evidence paths work

### 12. Generate one tool/skill registry and test the deployed contract

**Change:** Generate the `/ask` routing list, platform prompt, AGENTS documentation and tool schema checks from one versioned registry. Declare required capabilities, output requirements and fallback rules per skill. Resolve overlapping triggers and make all deployed skills discoverable. Return server build/schema versions in health/capability responses.

**Why/evidence:** This run observed 29 deployed tools versus 31 local definitions, with local `get_source_data` and `get_broker_themes` absent remotely. There are 25 local playbooks, 21 listed in `/ask`, and stale 13-tool/11-skill architecture documentation. Current local code therefore cannot be assumed to describe the served endpoint.

**Acceptance:** CI checks every playbook tool name and argument example against deployed `tools/list`; no unsupported call is generated. Tool and skill counts, names and hashes agree across artifacts or explicitly declare a compatibility version. Date/budget/source requirements are consistent between command and playbook.

### 13. Replace rigid call-count recipes with evidence requirements

**Change:** Keep bounded budgets, but route by required evidence: numeric fact, source table, recent event list, timeline, verified commitment, estimate or calculation. Reuse discovery/preflight within a session with a TTL, batch compatible facets, and reserve a recovery allowance. If tables fail, fetch precise relevant call passages before relying on an overall summary. Distinguish no-data from errors and respect source-gated branches.

**Why/evidence:** Several financial summaries lack the requested numbers while targeted chunks contain them. Broad top-k retrieval repeats paraphrases and can miss the latest event. A detailed question with multiple evidence needs may not fit a quick-lookup recipe. Conversely, extra calls cannot repair a wrong bucket or schema.

**Acceptance:** Each answered sub-question points to supporting evidence or an explicit missing requirement. No question is called complete merely because the recipe exhausted its calls. Compare targeted versus generic retrieval on these frozen cases; report completion and unsupported-claim rates, not tool-call reduction alone.

### 14. Strengthen final-answer validation and analyst usability

**Change:** Before finalization, check date, unit, basis, source citation, arithmetic and question coverage. End investment notes with explicit thesis invalidation conditions when requested. Label interpretation versus reported fact; show unresolved contradictions and their effect on the conclusion. Keep operational tool errors in a short coverage note and detailed trace rather than burying the financial answer. Preserve UTF-8 in evaluation exports: question-mark currency/operator corruption in some saved answers is a harness serialization concern, not proof that the native product renders those characters incorrectly. Diagnose any upstream text corruption separately.

**Why/evidence:** The independent judge found responder omissions even when evidence existed: missed cash/recoverability details, per-ton economics, capex guidance and thesis-invalidation requirements. Root answers also misdescribed empty facets as absent keys in two cases, and described an undocumented news mode as a SQL attempt in ACUTAAS_05. These are responder errors, not proof the documented options are unsupported. Honest caveats do not compensate for leaving available relevant evidence unused.

**Acceptance:** A requirement checklist and claim-to-source audit catch those omissions; missing versus empty fields are described accurately. No current/upcoming claim uses stale data silently. A critical fabricated figure or source causes a case failure irrespective of polished prose or weighted score.

### 15. Add analyst workflows only where data contracts support them

**Recommended additions/extensions:** earnings quality and cash conversion; valuation/scenario sensitivity; annual-report governance, related-party transactions and contingent liabilities; capital allocation and dilution; a company-specific KPI template by business model. Expand existing `financial-deep-dive`, `company-brief`, `earnings-preview` and `entity-tracker` where possible rather than adding synonymous skills.

**Why:** The current catalog covers many narrative intents. It does not by itself provide normalized statements, point-in-time estimates, annual-report footnotes or deterministic valuation calculations. Sibling annual-report/DRHP/backtesting work offers building blocks but is not proof those capabilities are accessible to `/ask` today.

**Acceptance:** Each workflow has required data availability, calculation definitions, cited examples and failure behavior. Valuation separates analyst assumptions from observed inputs and shows sensitivity, not an unsupported single target. Annual-report workflows trace material statements to exact original pages. No claim is made that the present 60 cases cover every analyst question.

## Release and evaluation sequence

1. Freeze this run as a baseline; keep original answers and independent judgments unchanged, with any judge corrections recorded separately.
2. Fix Priority 0 contracts and semantics, then run deterministic source/SQL/aggregation fixtures before model testing.
3. Replay this same 60-question set with the actual production model/client and unchanged question wording. Record native `/ask` execution, model/version, server version, prompts, tool traces, token usage and latency.
4. Have a blind judge evaluate both versions without knowing which is new. Score resolved task rate separately from factual quality and appropriate abstention; audit numerical facts and citations against original filings where available.
5. Add a held-out sample stratified by market cap, sector/business model and source density, plus explicit no-data/adversarial cases. The current 12-company random sample is an exploration set, not a market-wide accuracy estimate.
6. Run one sequential reliability test and a separate controlled load test; do not conflate their outcomes. Repeat selected ambiguous cases to quantify run-to-run stability.

**Proposed gates:** zero critical fabricated financial facts/citations; no wrong-quarter or future-as-of evidence; no false exhaustive/zero-coverage claim; all supported required numeric fields sourced or explicitly unavailable; a material improvement in fully resolved financial and event-list questions; agreed latency/error SLOs. Choose the numerical completion target after establishing which questions are answerable from independently verified source coverage.
