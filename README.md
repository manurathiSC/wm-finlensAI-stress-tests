# FinLens AI — stress-test results

Results of the stress tests run against the FinLens AI MCP server (`wm-finlensAI`) in September 2026. Each folder is one run, copied unchanged from `wm-finlensAI/scripts/eval/results/`. That folder is git-excluded in the main repo, so this repo is where the results are kept.

**Private:** the tool-call traces include full tool responses, among them broker-report text, company presentation content and internal service URLs.

## Runs

| Folder | Date | What it is | Status | Start with |
|---|---|---|---|---|
| `single_company_20260910/` | 10 Sep 2026 | **Main stress test.** 60 analyst questions (12 random stocks × 5), answered through `/ask` playbooks against the live MCP, each answer judged independently | Executed and judged | `report.md`, `improvement_plan.md` |
| `generic_research_20260911/` | 11 Sep 2026 | Tool-selection pilot: 13 questions on POLYCAB, TATAPOWER, WAAREERTL, DLF, run in Codex. Compares existing playbooks with a trial `company-research` playbook | Executed and judged (20 runs) | `REPORT.md` |
| `pr30_review_20260911/` | 11 Sep 2026 | Code/contract review for PR #30 and a new 120-question bank with expected tool routes | Questions prepared, **not run** | `review.md`, `questions.md` |
| `pr30_premerge_20260911/` | 11 Sep 2026 | Pre-merge live checks for PR #30 and the readiness gate for the 120-question run | Checks only | `README.md`, `stress_test_readiness.json` |
| `raw_source_agent_20260911/` | 11 Sep 2026 | 6-question run testing direct source-document retrieval | **Interrupted, not scored** | `replay_status.json` |
| `codex_setup_20260911/` | 11 Sep 2026 | Codex CLI connection setup used by the generic-research pilot | Setup only | `connection_result.json` |

## Where to find each part of the main test (`single_company_20260910/`)

| Question | File |
|---|---|
| What was asked | `questions.md` / `questions.json` |
| What the MCP answered | `answers/<CASE>.json`, or all together in `all_answers.md` |
| Which tools were called | `calls/<CASE>/*.json` (arguments, full response, error, latency); flat tables in `tool_calls.csv`, `tool_summary.csv` |
| Whether the tools and evidence were right | `judgments/<CASE>.json` (`workflow_compliance` score, `failure_attribution`); rubric in `judgments/rubric.md` |
| Which playbooks were tested | `skills` column of `scorecard.csv`; frozen copies in `snapshots/` |
| Overall numbers | `summary.json` |

## Left out of this copy

- `generic_research_20260911/cli/node_modules/` — the locally installed Codex CLI (about 400 MB, one file above GitHub's 100 MB limit). `cli/package.json` and `cli/package-lock.json` are kept, so it can be reinstalled with `npm ci`.
- `__pycache__/` folders.

## Known broken links

Some reports link to files outside their run folder, which are not in this repo:

- `single_company_20260910/report.md` → `../tool_analysis_report.md` (the 19 March run, in `wm-finlensAI/scripts/eval/results/`)
- `generic_research_20260911/REPORT.md` → `PR30_CHANGES_SUMMARY.md` (outside the eval folder in the main repo)

## Re-running

The helper scripts in each folder expect to run from inside the `wm-finlensAI` checkout (they import `claudeSupport/call_tool.py` and read its `.mcp.json`). Do not re-run responders into a completed run folder; start a new dated folder instead, as `single_company_20260910/README.md` explains.
