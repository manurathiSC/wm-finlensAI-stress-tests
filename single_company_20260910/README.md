# Evaluation artifacts

Start with [report.md](report.md) and [improvement_plan.md](improvement_plan.md).

| Artifact | Purpose |
|---|---|
| questions.md / questions.json | Exact 60 analyst prompts, company, category and as-of date |
| selection.json | Seeded 12-company selection, eligibility and discovered periods |
| coverage.csv | Recent publication dates and limited per-source coverage probes; counts are not exhaustive |
| manifest.json / snapshots/ | Frozen command, platform prompt, local MCP source and playbooks |
| deployed_tools.json | Actual HTTP MCP tools/list response at evaluation start |
| calls/CASE_ID/*.json | Exact real request arguments, full returned content, error, time and latency |
| answers/CASE_ID.json | Saved model-simulated answer and case trace references |
| judgments/CASE_ID.json | Independent dimension scores, resolution, omissions, evidence and recommendations |
| judgments/rubric.md | Scoring definition; quality is separate from task resolution |
| all_answers.md | Readable combined answer book with judgment links |
| scorecard.csv | One row per question for filtering by company/category/outcome |
| tool_calls.csv / tool_summary.csv | Baseline attempts, explicit errors and latency; empty results are not classified as errors automatically |
| summary.json | Aggregate counts and category outcomes |
| judge_improvements.csv | Granular per-case recommendations from the judge |
| improvements.json / change_backlog.csv | Fifteen prioritized cross-layer recommendations |
| static_probe_results.json | Synthetic counterexamples executing unchanged local function bodies |
| sequential_replays.json | Post-baseline identical-argument sequential diagnostics, excluded from baseline scores |
| correct_news_mode.json | Separate corrected-argument diagnostic for ACUTAAS exhaustive news |
| source_integrity.json | Current-versus-baseline hashes of reviewed application/prompt/skill files |
| validation.json / baseline_hashes.json | Final case/trace/score integrity checks and hashes of all 60 answers/judgments |
| judgments/independent_summary.md / synthesis_review.md | Independent final assessment and separate post-baseline attribution refinements |

## Method and reproduction

This is an agent simulation of `/ask` using actual deployed tools. It is not a native Claude CLI execution or an automated comparison of model providers. Two fresh answering agents and the root responder generated answers; a separate fresh-context agent judged evidence support and question completion. The root had prior code-review context. Read the report's limitations before treating the result as a product benchmark.

`runner.py` reads the existing `.mcp.json` connection in memory, passes it to the existing `claudeSupport/call_tool.py` through child-process environment variables, and saves request/response traces without credentials. Calls are read-only. It does not modify the MCP, index contents, source documents or application code. Helper scripts in this folder are evaluation artifacts.

Do not rerun responder/call scripts into this completed baseline directory: that would mix new evidence with already judged answers. Create a new run folder and manifest for a new endpoint/version/model. Native production evaluation should record actual model/client version, server build, prompt hashes and token usage.

To rebuild derived tables after intentionally completing/reviewing judgments:

```powershell
python scripts/eval/results/single_company_20260910/compile_results.py
python scripts/eval/results/single_company_20260910/build_report.py
```

These two commands only read saved evidence and rewrite derived report artifacts. `static_probes.py` uses synthetic in-memory data and no network; it is separate from the live stress test. `replay_failures.py` does make new live read-only calls and belongs only in a deliberate diagnostic run.

Financial statements were not independently re-audited from original exchange filings. The judge checks supplied processed records, arithmetic, provenance and uncertainty. A missing figure is not zero; a retrieved count is not necessarily exhaustive coverage; a high quality score on an abstention is not successful task completion. Detailed token/cost notes are approximate text proxies, not measured billing.
