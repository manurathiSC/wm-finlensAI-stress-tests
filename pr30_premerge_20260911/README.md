# Premerge changes and verification - 11 September 2026

Implemented locally on `manu-p0-fixes`, based on `f0cd17994c31367ce7022a8f9c3b0beb27b8fa5a`.
No commit, push, PR merge, UTIL workflow, infrastructure rollout, or Drive publication was performed.
These are additional working-tree changes; the existing GitHub PR does not acquire them until committed and pushed.

## What changed and why

| Area | Candidate behavior | Reason |
|---|---|---|
| Ordinary IDE questions | MCP supplies research instructions; all 25 playbooks append shared evidence/output rules | A plugin or `/ask` must not be necessary to receive the interpretation rules |
| Direct source retrieval | Reads ordinary source S3; explicit company/quarter, run/file selection, per-file availability and provenance; legacy raw-document tool delegates to it | Vector top-k retrieval cannot provide complete tables or establish that a missing artifact exists |
| Broker source documents | `include_document=true` retains complete processed JSON; selects the matching company instead of the first company | Complicated questions need fields omitted from compact broker summaries |
| Broker consensus | Selects latest eligible retrieved report per house before display truncation; matches catalysts/risks to its vintage; exposes errors and bounded coverage | Old reports and retrieval failures must not produce a misleading current consensus |
| WTT credibility | Population `delivery_rate` stays null in direct and peer scorecards; lists are labelled editorial examples | Upstream selected met/missed examples are not an exhaustive outcome ledger |
| Financial units | Raw INR fields retain their values with explicit units; EPS remains INR/share; accounting/estimate ambiguity is explicit | Raw rupees were being presented as crore, and year labels did not prove reporting basis |
| Historical dates | Historical fundamentals cap valuation at the requested date; joined factor dates are visible; unsupported historical snapshots are rejected | Latest values must not silently answer historical questions |
| Eligibility | Missing inputs remain unknown; `eligibility_complete=false` identifies unavailable institutional checks | Passing supported MF/SDP rules does not establish full WM eligibility |
| News/divergence | Requires usable dated scores; explicit comparison window and as-of; no evidence produces an insufficient/not-assessed state | Missing, stale or unscored evidence cannot establish alignment or a stable trend |
| Source calendar | Shared inclusive day bounds use IST, matching upstream writers; future management metadata is defensively rejected | Independent review demonstrated first-day exclusion and next-day admission with UTC boundaries |
| Timelines | Quarter-scoped WTT/news, distinct-quarter persistence, visible dependency errors; retrieval presence is separated from business direction | Repeated search hits alone cannot establish escalation or resolution |
| NAV | Per-fund limits, calendar-month endpoints and actual dates; unavailable horizons stay null | Short history must not be reported as a one-year return |
| Playbooks/docs | Corrected units, field names, quintiles, credibility rules, source choices, risk rules and earnings-event timing | Correct tools are insufficient if their consumers still interpret them incorrectly |

Direct source documents remain **processed pipeline JSON/text**, not original PDF binaries. This improves access to complete extracted content; it does not recover facts omitted upstream or create missing recent documents.

## Verification completed

- **45 offline regression tests passed**, including MCP dispatch for every one of the **25 playbooks**, 31-tool registration, source selection/error fixtures, broker vintage/consensus, units, historical boundaries, NAV endpoints and filter-enforcing IST cases. See `regression_results.xml` and `backend/app/mcp_server/tests/test_contracts.py`.
- **11 live read-only database checks passed**. The schema check covers **19 distinct tables**. Tool checks include fundamentals, ownership, eligibility, screening and liquidity on RELIANCE; fundamentals/eligibility for the 12 benchmark stocks; historical valuation cutoff, null market-cap-rank eligibility, and insufficient NAV history. See `live_summary.json` and individual result JSON files.
- The first NAV smoke attempt used a nonexistent sample fund ID. The harness was corrected to discover an existing fund before rerunning; this was a fixture error, not a successful initial check.
- Independent code review found the IST defect, reproduced it, and verified its closure with **43 passing tests at that checkpoint**. The final two tests additionally verify MCP playbook dispatch and valid multi-date news trends. See `independent_code_review.md`.
- Local **plugin 0.3.1** rebuilt; archive integrity and all 25 skill bodies match backend sources plus shared standards. See `plugin_validation.json`. The optional local marketplace tree was not refreshed or published.
- Python compilation and Git whitespace checks completed. Ruff is not installed in this environment, so no Ruff pass is claimed. The generic application test configuration was not used against live databases.

The database probes ran local candidate tool functions against live PostgreSQL with transaction read-only enforced. They are not a hosted candidate rollout or a full IDE-agent evaluation. Local candidate S3 operations were tested with controlled fixtures; usable local AWS credentials were not available for live candidate S3 verification. Earlier hosted evidence came from a different image and is not relabelled as candidate evidence.

## Stress-test readiness and remaining work

The existing bank contains **120 questions across 12 companies**, selected using recorded source coverage. Its question text exactly matches the blinded responder input. Expected routes and judge requirements remain separate. See `stress_test_readiness.json` and `../pr30_review_20260911/responder_prompts.json`.

**Zero of these 120 questions has been executed as a full ordinary-question IDE-agent run.** The earlier 60 simulated answers are retained as qualitative failure evidence. They are not a comparable numerical baseline for this candidate.

The next sequence is:

1. Validate live candidate S3 access in a credentialed environment, including one known available presentation, concall and broker source, ambiguous selection, and a deliberately missing artifact. This can be done before merging with an isolated candidate process.
2. Review and commit/push these additional changes. Once approved for deployment, merge the application change and the generated infrastructure tag PR; an application merge/build alone does not roll out the new server.
3. Verify the serving image, 31 tool schemas, shared playbook standards and source/database health on the actual endpoint.
4. Run ordinary questions through the chosen IDE agent, without `/ask`, forced routing or expected-answer hints. Start with an intent/coverage pilot, then run all 120.
5. Independently judge source validity, required deliverables, arithmetic/units, freshness and unsupported claims. Distinguish a safe partial answer or abstention from a fully resolved answer. Record ordered calls, raw responses, final citations, client/model/build identities and latencies.
6. Combine failure categories with the earlier review and historical findings. If comparing Claude and Codex, execute and report 120 questions separately for each client/model configuration.

`combined_backlog_after_fixes.csv` updates all 15 historical improvement items while retaining the previous review columns. Larger upstream work remains open: a durable coverage catalog/backfill, exhaustive commitment/report ledgers, normalized sourced financial facts, stable entity transitions, and a general evidence-based budget policy. These fixes do not assert that every financial-analyst question is answerable.

Implementation and trace artifacts are local; `scripts/eval/` and `claude-plugin/` are excluded by this checkout's local Git configuration. The application code, regression tests, consumer guide and root documentation are visible in the working-tree diff. `candidate_manifest.json` records their hashes for review.
