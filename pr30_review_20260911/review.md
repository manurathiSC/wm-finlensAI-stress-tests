# PR #30 review and stress-test readiness — 11 September 2026

**Recommendation: the VPN/SQL execution blocker is cleared, but do not treat this PR as analytically validated yet. Fix the unit contract, credibility denominator, broker truncation and inconsistent playbook contracts before releasing these as completed fixes.** No application code was changed by this review, and nothing was merged, deployed or copied to Drive.

## What was actually tested

The checkout initially contained `8cf6e939c90503bdc35c2937763a6fa0fed03281`, following `b7dbde2`, matching the two commits described in the request. Another actor committed `f0cd179` during this review to add the missing news schema probe. Its diff was reviewed separately: it only adds that probe and changes `health_check` to call it. Function-level comparison confirms the other server functions tested did not change. Source hashes and both revisions are recorded. Remote GitHub PR metadata was unavailable to this session, so this is a review of those local commits, not an assertion about the current remote PR head.

| Evidence | Result | What it establishes |
|---|---|---|
| Live PostgreSQL column probes | All 20 table-select probes passed, covering 19 distinct tables including the added `news_themes` probe | Tables and selected columns exist and are readable |
| Five repaired paths through actual local MCP functions | `get_fundamentals`, `get_shareholding_data`, `get_stock_eligibility`, `screen_stocks`, `get_liquidity_profile` all returned data successfully | PR SQL and tool serialization execute; four company tools used RELIANCE; the screener used its supported universe filters |
| Broader local batch | Seven tools executed successfully over 12 companies; fundamentals, ownership and liquidity each returned 12 rows; 60 factor buckets checked | Broader integration coverage beyond RELIANCE |
| Live arithmetic/serialization checks | Liquidity conversion, ownership delta, bucket bounds and finite JSON checks passed | Selected numeric invariants hold; this does not validate every financial meaning |
| Revenue-unit cross-check | **Failed** | The returned financial units contradict the tool description |
| Targeted synthetic/static contracts | 4 passed, 10 failed; independently reviewed | Reproducible counterexamples, **not a production failure rate** |
| Hosted MCP | 31 tools; health returned `ok` but no new schema block | Hosted coverage can be inspected, but it is not evidence that PR #30 is deployed |
| Local AWS-backed tools | Blocked by unavailable usable credentials | Local full `/ask` cannot be represented as executed; VPN access and AWS authentication are separate |
| Existing unpacked plugin | Version 0.3.0; all 25 skill bodies match current sources and shared output standards | Packaging consistency only; matching sources also reproduces their remaining mistakes. No ZIP rebuild, Drive copy or publication performed |

Evidence: `pg_*_schema*.json`, `local_tool_*.json`, `batch_*.json`, `contract_tests.json`, `validation.json`, `hosted_health.json`, `plugin_consistency.json`, and `independent_review.md` in this directory. `execution: OK` in raw probe records means the Python/HTTP call completed; inner tool errors and absent data must still be examined. The summarized outcomes above do so.

## Findings that need changes

### P1 — Financial values are described as crore but returned as rupees

`backend/app/mcp_server/server.py`, `get_fundamentals`, says “Revenue/profit values are in INR crores where applicable.” The SQL returns the underlying numeric values without unit conversion.

Live example: POLYCAB `total_revenue_2026 = 288,837,920,000`. Its recent Q4 FY26 presentation, page 4, reports FY26 consolidated revenue of **288,838 million rupees**. Correct conversion gives **28,883.792 crore** from SQL and **28,883.8 crore** from the presentation; the difference is rounding. Trusting the tool's crore label would overstate revenue by **10,000,000×**. This is a unit-contract defect exposed by the repaired SQL, not an observed fabricated agent answer.

**Change:** return explicit currency, scale, fiscal period, reported/estimated status and accounting basis per metric. Either convert monetary values consistently or label raw INR accurately; EPS, ratios and percentages need their own units. Add this live cross-source example as a release regression. Evidence: `financial_unit_evidence.json`. Independent validation is appended to `independent_review.md`.

### P1 — The new delivery rate still measures selected examples

The cap guard is a real improvement, but `get_credibility_data` still divides `cv_met` by `cv_met + cv_missed` when neither list fills its cap. Upstream `wm-aiConcall/wtt/prompts.py:191–196` asks for **3–5 material examples in each list**, and `wm-s3Vector/wtt/vector_utils.py:305–314` indexes those lists directly. Retrieving every example does not make them an exhaustive set of assessed commitments. Counting `wtt_action` rows separately does not establish correspondence or repair the numerator.

The fixture returns three met examples, three missed examples and 40 tracked actions; the revised tool reports a 0.50 delivery rate. That is not an established population rate. `compare_peers` also retains its separate old met/missed ratio, so fixing one entry point is insufficient.

**Change:** withhold the population rate until there is a deduplicated commitment ledger with stable IDs, outcome, due date, assessment date, supporting evidence and denominator eligibility. Separate pending, not yet assessable and insufficient evidence. Use the same aggregation in direct credibility, peer and timeline tools. Keep example counts explicitly labelled as examples. Raising `top_k` is not a remedy for upstream editorial selection.

### P1 — Broker consensus can discard a newer report already retrieved

`get_broker_data` fetches a larger candidate set with `since_date`, truncates `recs` back to `top_k`, then applies `_latest_per_broker`. The helper itself passes a basic latest-report test. The full tool fails when a newer report is outside the first display-sized slice: it was fetched, then discarded before deduplication. Semantic rank is not date order. Candidate completeness is also unreported, and `_fetch` still converts every upstream error to an empty list.

**Change:** apply date eligibility and latest-per-house selection before display limits; fetch deterministically or report candidate limits. Preserve per-facet failures instead of declaring empty coverage. Distinguish report-date CMP from a current price. Keep the normalized broker ID separate from display name and expose the selected report date and source ID.

### P1/P2 — Corrected tool contracts are not propagated to every playbook

Observed inconsistencies:

- `risk-screen.md:53` requests removed `ptt_fail`, `promoter_pledge_flag`, `roe_bottom_10_perc_flag` and fail comments, while its sample output can still say “All pass.” Supported MF/SDP checks cannot establish full WM eligibility.
- `narrative-divergence.md:18,55` requests `P_ratio`/`N_ratio`; the tool now returns sentiment ratios and `action_mix` instead. `company-brief` has a stale `P_ratio` reference too.
- Six checked playbooks retain `/4` bucket output templates: quant-profile, conviction-check, risk-screen, sector-scan, adaptive-sector-report and dc-theme-portfolio-report. Corrected prose does not remove conflicting output examples.
- Smart-money and quant-profile still request ownership field names such as `mf_shareholding_qoq`; the tool returns `mf_shareholding_pct_abs_change`. Several other renamed ownership fields remain in sector-report instructions.
- Smart-money correctly rejects “AUM increase = inflow,” but `get_mf_nav`'s tool description still recommends that invalid interpretation.

**Change:** audit producer fields against every consumer, including shared rules, examples, local `/ask`, the platform prompt and generated plugin. Represent unavailable eligibility checks explicitly and prevent a complete eligibility verdict when they are missing. Add contract checks for field names, units, bucket denominators and output enum values. A valid plugin bundle can contain semantically inconsistent instructions.

### P2 — Divergence needs a dated, usable evidence window

No-news now returns `insufficient_data`, and planned/executed tags no longer determine sentiment. Both pass their targeted tests. However, rows with no news sentiment measurements still produce “aligned,” and news is filtered only by ticker. A 2024 item can be compared against a Q1 FY27 call.

**Change:** define an as-of date and an explicit news/event comparison window, count usable sentiment observations on both sides, and return `insufficient_data` when either side is unscored. An earnings-related window may extend beyond fiscal quarter-end; do not blindly constrain it to the fiscal quarter. Expose unique article counts separately from theme-chunk counts.

### P2 — Raw-document compatibility is promised but not implemented

The module header and local prompts call `get_raw_document` a deprecated alias. Its body remains the legacy implementation: concall paths omit the quarter folder, and PPT uses the vector bucket as a source-file bucket. The revised skills point to working `get_source_data`, which improves the main path, but old clients retain the failures.

**Change:** either implement delegation with documented legacy section behavior, or clearly remove the compatibility promise and define migration behavior. Test concall, PPT, broker and supported section selectors. The recorded synthetic alias check exercises concall only.

### P2 — Remaining event-date, temporal and NAV limitations

- The earnings-reaction playbook now discloses its broadcast-date proxy, but still uses it as the event even though it may be a later filing date. Disclosure does not turn a filing-window return into an announcement reaction. Retrieve the actual results timestamp or return a clearly different, limited analysis.
- NAV calculations choose the nearest available observation without requiring horizon coverage. Nine days of history produce identical 1M/3M/6M/1Y returns in the fixture. Require suitable historical endpoints and report actual endpoint dates.
- SQL joins combine independently refreshed datasets. Fundamentals exposes valuation dates, but screen outputs omit valuation and factor dates. A historical fundamentals request would still join latest valuation data; the live table only supplied one RELIANCE snapshot, so that historical scenario was **not live-validated**. Either support an as-of contract across inputs or reject unsupported historical semantics explicitly.
- A missing market-cap rank with MF ownership 3% and SDP 0.3 returns an all-cap fail in the SQL expression, although the unavailable rank could satisfy the large-cap branch. Preserve unknown outcomes where missing inputs could change the decision.

## Stress-test coverage and the revised question bank

The earlier 60 questions remain useful regression inputs, but their scores are not a reliable baseline: deployed version mismatch, weak PPT/WTT coverage, compound prompts and manually apparent skill intent confounded the result. Independent review also confirms ACUTAAS_04 should be partial, not resolved. FREDUN's honest abstention does not constitute completion of the broker request. Original results were preserved.

`combined_backlog.csv` maps all 15 earlier recommendations to current evidence, the remaining change and the reason for it. Items not rerun are marked accordingly. A separate provenance audit found **60/60** historical answer questions match their canonical question records and all answer/judgment IDs match. Category suffixes rotate between companies; there was no question-ID misassignment. The calibration problem is distinct from record integrity.

**120 new natural-language prompts are prepared across 12 companies**, with expected routes and required deliverables stored separately from responder input. They cover factual financials, profitability drivers, ownership, investability, recent developments, credibility, broker consensus, event reactions, business mix, quant signals, divergence, previews, dated prices, relative returns, project tracking and valuation. A larger question count alone is not evidence of quality: coverage gates and blinded judging are mandatory.

Selection used seed `20260911`, sampled from 39 tickers with Q1 FY27 concall discovery entries and some PPT source history. This is deliberately coverage-enriched, not representative of the whole stock universe. The 12 are WAAREERTL, POLYCAB, ADANIENT, STLTECH, BBOX, E2E, TATAPOWER, SAIL, DLF, INOXWIND, CENTURYPLY and AURIONPRO.

Actual source probes found:

- Recent Q1 summaries for **11/12**. SAIL's discovery entry exists but its returned summary and broadcast date are missing; its Q4 summary is available.
- Q4 presentations for **7/12**, dated April/May 2026. Q1 presentations for **0/12**.
- Recent Q4 raw WTT assessments for **WAAREERTL only** in these probes. Older WTT vector samples exist for several other companies; that is not proof of coverage within the six-month window.
- Quantitative batch results for all 12 companies. Broker, news and verified announcement-date coverage still require question-level checks.

This separates success-path tests, honest missing-data handling and ingestion gaps. It avoids repeating the earlier mistake of assigning a rich-source question to an unsupported company-quarter and interpreting the outcome as a general model-quality score.

Files: `questions.md` for review; **`responder_prompts.json` only** for the answering agent; `question_bank.json` for hidden route alternatives, required outputs and source gates; `coverage_summary.csv` for verified availability; `benchmark_manifest.json` for execution requirements. There are **zero new complete `/ask` answer runs** in this review. Schema probes, batch calls and synthetic cases must not be counted as those answers.

One reviewer harness mistake is retained transparently: 12 first-pass WTT probes used unsupported `source="wtt"`. Those errors are **excluded from product-defect counts**. Corrected probes use `source="concall", doc_type="wtt_action"` and have separate trace files.

## Recommended implementation and release order

1. **Before merge:** fix the revenue units, withhold invalid population delivery rates, move broker deduplication before truncation, and repair all consumer contracts. Re-run the failing cases and the schema/tool smoke tests. Keep changes scoped and reviewable; this review does not modify them.
2. **Before a quality claim:** add typed coverage/error states, source IDs and timestamps; define metric basis and time windows. Make missing data distinct from failed retrieval. Improve WTT and recent PPT ingestion where the coverage matrix shows gaps.
3. **Run the actual paired benchmark:** pin old/new builds, model settings, prompts and playbooks; verify each case's data; execute the natural question through routing and playbook selection; save every call and answer; judge blinded to build and prior scores. A required-deliverable gate must prevent “resolved” when material requested components remain missing. Report coverage, completeness, correctness, uncertainty, latency and cost separately.
4. **Deploy only after the fixes and checks:** application merge/build, then the corresponding infra image-tag merge under the documented deployment process. Check tool schema/build identity and the full health table block, then run hosted smoke and stress cases. Publish plugin/prompt changes only after their semantic checks pass. Merge alone is not deployment, and a tool count of 31 alone is not version verification.

The database access needed for step 1 now works. A local narrative `/ask` run additionally needs usable AWS credentials; alternatively, an appropriately deployed candidate endpoint can supply the new code. No merge or deployment is required merely to continue the local SQL and synthetic regression checks.
