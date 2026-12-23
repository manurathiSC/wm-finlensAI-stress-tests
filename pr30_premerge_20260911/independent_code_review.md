# Independent premerge code review — 11 September 2026

**Final status: the timestamp blocker below is resolved in the subsequently reviewed working tree. See the final verification addendum. No remaining blocker was found in this bounded review.**

Reviewed the current working files directly: broker retrieval and source retrieval/compatibility, divergence and its helpers, quantitative units/eligibility/as-of behavior, NAV calculations, and associated playbook consumers. No network or database calls, application edits, commits, merges, or deployments were performed. I independently ran the supplied offline suite: **34 passed**. Additional mocked checks used real function bodies and enforced the generated timestamp filters.

## P1 — New date filters use UTC boundaries for IST date stamps

**Location:** `server.py`, `analyze_divergence`, lines 2773–2780 at review time; `track_over_time`, news filter construction around 3405–3407. Shared date conversion belongs in `analysis_helpers.py`.

The source writers explicitly store date stamps at **midnight IST**: `wm-s3Vector/news/vector_utils.py:93–113` and `concall/vector_push.py:55` onward. The new MCP filters construct midnight **UTC** instead. This is a 19,800-second discrepancy that affects the exact inclusivity promised by these tools.

Offline reproduction against the actual `analyze_divergence` function, with the mocked index enforcing its filters:

- Request `date_from = date_to = as_of = 2026-08-01` for Q1 FY27.
- A valid 1 August news row has IST date stamp **1785522600**. The generated lower bound is **1785542400**, so this in-window row is discarded by the index. The result has zero news themes.
- A 2 August concall row has IST date stamp **1785609000**. The generated 1 August upper bound is **1785628799**, so next-day management evidence is admitted. The function returns `management_tone.label = bullish` and `chunks_scored = 1` using that future row. There is no equivalent management-date post-filter to reject it.

This is a demonstrated synthetic implementation defect, not a measured live incidence. It should be corrected before merging the new temporal guarantees. Convert inclusive calendar-day boundaries using the same IST convention as the writer; use the next IST midnight as an exclusive upper bound (or one second before it). Reuse the helper for timeline/news/broadcast filters. Keep a defensive date check on returned management evidence where date metadata is available. Existing generic search date-filter callers use similar conversions and should share the correction where practical.

**Required regression tests:** enforce generated filters against real IST-anchored stamps; include first-day news, last-day news, and next-day management evidence. The existing tests assert that a date filter exists, but their mocks return records independently of its numeric boundaries, so they do not catch this defect.

## Other reviewed changes

No other new premerge blocker was confirmed in the requested scope. WTT examples no longer establish population delivery rates; latest broker recommendations are selected before display truncation; source compatibility delegates to the replacement; monetary unit metadata retains raw INR without scaling EPS; historical fundamentals cap the valuation snapshot; unsupported historical ownership/eligibility requests fail explicitly; full eligibility remains unavailable; and NAV returns require a suitable calendar-month endpoint.

The working files changed during review. Rechecking the latest broker/source bodies showed additional safeguards already added: catalysts/risks are limited to the selected report vintage, and malformed plan/exec objects produce an explicit invalid/partial result rather than an empty success. I do not report those intermediate concerns as outstanding defects. The 34-test run predates these latest safeguards; rerun the expanded suite on the final frozen diff.

This review is conditional on fixing the timestamp boundary defect and completing final tests/live probes on that exact version. It is not confirmation of hosted deployment or full end-to-end analyst-answer coverage.

## Final verification: timestamp blocker resolved

I independently inspected the corrected helper, its call sites, broker date fallback, defensive management filter, and new regression tests, then reran the offline suite: **43 passed in 1.77 seconds**. No network or database calls were made in this verification.

`analysis_helpers.source_day_bound` now constructs midnight in IST and the inclusive upper bound as the next IST midnight minus one second. Divergence news/broadcast filters, timeline news filters, generic vector date filters, earnings lower bounds, and single-company news date filters use this shared conversion. Broker timestamp-only dates are decoded in IST as well.

The new test actually applies the numeric filters to upstream-compatible date stamps. For the original 1 August counterexample it verifies bounds **1785522600 through 1785608999**, retains the 1 August news row, and excludes the 2 August management row. A separate test proves the management post-filter rejects future metadata even when a mocked index ignores the requested bound. This addresses both demonstrated failure modes; the P1 finding is closed.

The related news-trend change also passes checks for empty, unscored, non-finite, and single-date evidence: these produce `not_assessed`, and missing usable scores do not become zero-valued sentiment. No remaining blocker was found in this bounded timezone/test review. The main agent's reported 11 live checks were not independently executed by this reviewer; hosted deployment and full analyst-answer stress testing remain separate verification stages.
