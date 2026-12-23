# Matched pilot comparison: G01 and G05

**The prototype improves broker/valuation inclusion on this full brief, but does not yet deliver a complete brief and does not improve the exact-metric case.** The baseline retrieves important recent news that the candidate misses. These are two matched cases, not a system-wide success estimate.

| Case | A baseline | B prototype | Observable difference |
|---|---|---|---|
| G01 investment brief | Partial; broker gate failed; 6/12 diagnostic score; 10 data calls; 158.11s | Partial; broker gate passed; 9/12; 12 data calls; 159.11s | B uses four source reports, EPS assumptions, dated price and valuation calculations. A uses SQL news and captures September downgrade/competition developments that B misses. |
| G05 quarterly revenue | Resolved; 12/12; 2 data calls; 41.09s | Resolved; 11/12; 3 data calls; 69.66s | Same correct number and source. Both stay in quick-lookup; B adds an unnecessary summary before the financial source. |

Scores diagnose evidence selection and execution and are not completion percentages. Both arms substantively resolve the single-metric question; neither resolves the full brief. No material fabricated financial claim was found in these four audited answers.

G01 shows why broker-attempt metrics alone are inadequate. B actually reads and uses dated broker research, correctly distinguishing July report targets from September valuation calculations. However, B's dated news query uses semantic mode and fails authentication. A's otherwise equivalent request specifies `mode="filter"` and returns September 2 downgrade and September 8 competition themes. This provides matched live evidence that a suitable SQL path worked during the experiment; B's news gap cannot be attributed solely to unavailable data. The candidate appropriately labels its answer partial, but it leaves an important recovery untried.

Conversely, A's broker discovery failure is not equivalent to attempted research retrieval: direct broker files are not requested, while B successfully retrieves four Q1 files. Both arms make exact 11 September snapshot requests without recovering the latest eligible dated snapshot. The next isolated revision should specify date-range SQL news, source alternatives after dependency failures, latest-on/before semantics, and mandatory-evidence priority before optional enrichment. Preserve this frozen pilot when evaluating that revision.

The prototype need not force every narrow question through a planner: both G05 runs correctly select quick-lookup. B's extra source call and longer observed duration argue for testing efficiency separately from correctness. Do not promote one noisy elapsed-time difference into a general latency claim.

The question/model/date/tools are matched by experiment configuration, but these are individual stochastic executions with different tool choices. No claim of statistical superiority, production routing integration, or deployment readiness follows. Per-case evidence and question/answer hashes are stored in the accompanying JSON judgments.
