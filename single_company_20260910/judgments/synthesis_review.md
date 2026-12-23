# Post-baseline synthesis review and attribution amendments

All 60 case judgments and independent_summary.md were completed before this review. Baseline scores and outcomes remain unchanged. This review uses saved endpoint contracts, baseline/replay traces and the parent report/plan; it does not independently verify application or sibling-pipeline source code, original filings or live services.

## Report consistency

The rebuilt report matches the independent results: 60 judgments, 8 resolved, 44 partially resolved, 8 appropriate abstentions; mean quality 86.31/100. The valuation category correctly contains one partial result and one abstention, mean 78.75. Independently counted baseline answer trace references total 410. The report appropriately separates agent simulation from a native production Claude /ask benchmark, task completion from quality, and static fixtures from observed company-data prevalence.

The overall conclusion and priorities are consistent with the saved evidence. No material evidence mismatch was found in the described baseline/replay outcomes. Static code/producer claims, sample-universe reproducibility, file-integrity assertions and AWS session diagnosis are reported by the parent and were not independently audited here.

Suggested wording refinement: replace 'Financial truth was checked against the returned processed records' with 'Answer factual consistency was checked against the returned processed records.' Processed summaries can themselves be wrong; agreement with them is not a financial-truth audit. Encoding corruption is established in saved evaluation artifacts, not independently localized to a specific serialization stage and not established as a native product rendering defect.

## Independent contract refinements

1. **ACUTAAS_05 news fallback:** deployed_tools.json documents mode='filter' for direct SQL and mode='search' for vector/semantic retrieval; inputSchema accepts arbitrary strings with default 'search'. Baseline used mode='sql'. The baseline timeout establishes a failed invocation, not a failed documented SQL query. The exact replay at calls/diagnostic_sequential_replay/2026-09-10T111318407743+0000_84688a_get_news_data.json returns an empty-input embedding error. The corrected filter call at calls/diagnostic_correct_news_mode/2026-09-10T111325698243+0000_512893_get_news_data.json returns []. This independently supports respondent argument/description error and a permissive-schema problem. Empty corrected retrieval still does not establish exhaustive real-world absence. Any baseline judgment phrase calling the fallback 'SQL-mode' should be understood as the submitted argument label only; it is not verified backend attribution. No baseline score or answer has been rewritten.

2. **COROMANDEL_04 and SHILPAMED_04 missing trajectory:** the saved get_news_data contract explicitly supports compute_trend only in search mode. Both cases submit mode='filter' with compute_trend=true and receive raw rows. This is expected documented behavior, not evidence of a missing backend feature or failed trend implementation. Their blind judgment entries accurately describe the returned shape but should not be read as attributing this absence to a tool defect. The extra argument reflects a respondent expectation mismatch; the answers properly avoid inventing a trajectory. Source sparsity/duplication and the independent undated analyze_divergence issue remain valid observations. Relevant traces: calls/COROMANDEL_04/2026-09-10T110543619287+0000_80107a_get_news_data.json and calls/SHILPAMED_04/2026-09-10T103924403580+0000_f3d425_get_news_data.json.

3. **Empty facets:** original FSL_04 actions_planned and WELCORP_05 themes_analyst keys are present with empty arrays. This supports the existing minor respondent-wording finding, not an unsupported-selector claim. Empty evidence cannot demonstrate that management had no plans or analysts asked no questions.

## Replay implications

Saved identical-argument replays recover nine PCBL price rows and a WELCORP two-quarter timeline after baseline timeouts. These results demonstrate transient availability differences for those attempts; they are not retrospectively credited to the baseline answers and do not establish why the timeouts occurred. WELCORP fundamentals still returns UndefinedTable, FSL liquidity still returns UndefinedColumn, and PCBL raw PPT still returns NoSuchBucket. These are reproducible capability failures in the selected replays. Six selected calls cannot determine a stable production failure rate or throughput limit.

Evidence: sequential_replays.json plus its exact referenced diagnostic result files; correct_news_mode.json; deployed_tools.json; relevant case judgment and answer files. No additional live tool calls were made by this evaluator.
