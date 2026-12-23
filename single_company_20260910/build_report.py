"""Render the consolidated review from frozen evaluation artifacts."""
import hashlib
import csv
import json
import re
from pathlib import Path

R=Path(__file__).resolve().parent
root=R.parents[3]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
s=read(R/'summary.json');selection=read(R/'selection.json');manifest=read(R/'manifest.json')
checks=[]
for f in manifest['source_files']:
    p=root/f['path']
    checks.append({'path':f['path'],'baseline_sha256':f['sha256'],'current_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'unchanged':hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']})
(R/'source_integrity.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
out=s['task_resolution'];n=s['judged_cases']
rows='\n'.join('| '+k.replace('_',' ')+' | '+str(v['cases'])+' | '+str(v['outcomes'].get('resolved',0))+' | '+str(v['outcomes'].get('partially_resolved',0))+' | '+str(v['outcomes'].get('appropriate_abstention',0))+' | '+str(v['mean_quality'])+' |' for k,v in s['category_results'].items())
replay_note='Sequential diagnostic replay is pending.'
if (R/'sequential_replays.json').exists():
    replay=read(R/'sequential_replays.json')
    rr=[]
    for x in replay['replays']:
        v=x['replay_result'];rendered=str(v)
        if 'UndefinedTable' in rendered:label='Persistent: missing SQL table rebal_data_dump_merged'
        elif 'UndefinedColumn' in rendered:label='Persistent: missing liquidity SQL column'
        elif 'NoSuchBucket' in rendered:label='Persistent: missing raw-PPT S3 bucket'
        elif 'empty string' in rendered:label='Invalid empty embedding input; baseline used undocumented mode=sql'
        elif isinstance(v,list):label=f'Recovered: {len(v)} rows'
        elif isinstance(v,dict) and 'by_quarter' in v:label='Recovered: two-quarter timeline'
        else:label=str(v.get('error','Returned data / no explicit error'))[:150] if isinstance(v,dict) else rendered[:150]
        label=label.replace('\n',' ').replace('|','/')
        rr.append(f"| {x['baseline_case']} / {x['tool']} | {x['baseline_elapsed_seconds']:.1f}s | {x['replay_elapsed_seconds']:.1f}s | {label} |")
    replay_note='After all answer cohorts finished live calls, selected requests were repeated with identical arguments and one outstanding request. These diagnostics did not replace baseline answers or judgments.\n\n| Case / tool | Baseline latency | Replay latency | Replay result |\n|---|---:|---:|---|\n'+'\n'.join(rr)+'\n\nSee [complete replay evidence](sequential_replays.json). This small replay distinguishes reproducible failures from some transient failures; it does not establish a production throughput limit or statistically stable error rate.'

report=f'''# FinLens AI: single-company analyst stress test and combined review

**As of 10 September 2026.** Scope: `/ask`, deployed MCP tools, skill playbooks and the supporting data pipelines. No application code or deployed data was changed.

## Conclusion

The current system can produce useful company analysis, particularly recent developments, management commentary, project milestones and questions for the next earnings call. It is **not yet reliable enough to answer the full range of detailed single-company analyst questions**. The main constraint is the evidence and calculation path: original financial tables fail to load, some SQL capabilities are broken, source coverage is uneven, and several analytical outputs have incorrect or ambiguous semantics. Adding more skill names alone will not resolve these gaps.

Across **{n} independently judged answers**, **{out.get('resolved',0)} fully resolved their question ({100*out.get('resolved',0)/n:.1f}%)**, **{out.get('partially_resolved',0)} were partially resolved**, and **{out.get('appropriate_abstention',0)} appropriately abstained**. The weighted answer-quality mean was **{s['mean_quality_score']}/100**, which must not be confused with task completion or verified financial accuracy. Cautious, well-sourced partial answers can score highly. The judge flagged critical fabricated-claim issues in **{s['critical_flag_cases']} cases**; this is a finding about these generated answers and supplied evidence, not proof the underlying extracted data is correct.

Start with the [prioritized change plan and acceptance tests](improvement_plan.md). Inspect individual results in the [scorecard](scorecard.csv), [complete answers](all_answers.md), and [per-case independent judgments](judgments/). The [code evidence map](source_references.md) links the cross-repository findings to exact source locations.

## What was actually tested

- **12 stocks, five questions each, 60 questions:** {', '.join(selection['tickers'])}.
- Selection was a reproducible uniform sample, seed **20260910**, from **866** eligible tickers with both Q4 FY26 and Q1 FY27 source runs among **1,282** discovered tickers. Recent call evidence was checked; full coverage in every source was not assumed or required. This deliberately exposes the experience of companies with sparse secondary data.
- Questions use disclosures published **10 March–10 September 2026**. Current documents may quote older figures as explicitly labeled comparators. Exhaustive-news cases use 1 August–10 September. Question specifics were grounded in coverage discovery, then each answer collected its own case evidence.
- Every company has latest-developments, financial-reconciliation and project/commitment questions. Rotating questions test credibility, brokers, risks, divergence, previews, valuation, ownership, price reaction, quant context and exhaustive news. See the [exact question set](questions.md).
- Responders simulated the unchanged `/ask` command, loaded the deployed playbook and called the real configured HTTP MCP endpoint through the existing `call_tool.py`. **This was not a native Claude CLI `/ask` run.** It evaluates the command/playbook/tool flow under an agent simulation, not a measured production-model accuracy benchmark.
- Two fresh-context answering agents handled 20 cases each. The root agent handled 20 and had seen the earlier static review; those answers may benefit from that knowledge. An independent fresh-context judge reviewed all saved answers against their actual tool traces, without the previous review or application code during its blind pass. It is a separate agent, not an independent human or original-filing auditor.
- Calls, arguments, complete responses, errors, timestamps and latency were saved. Failed attempts count. Answers were retained as judged rather than rewritten to improve baseline scores. Any rubric correction is separately documented by the judge.

The [manifest and snapshots](manifest.json), [selection record](selection.json), [source-coverage probes](coverage.csv), [rubric](judgments/rubric.md), and [source-integrity comparison](source_integrity.json) make this reproducible. Coverage rows are limited probes, not exhaustive counts. All {len(checks)} snapshotted application/prompt/playbook files remained unchanged: **{all(x['unchanged'] for x in checks)}**. Existing user modifications to `CLAUDE.md` and `claudeSupport/call_tool.py` were left in place.

## Results by analyst question type

| Question type | Cases | Resolved | Partial | Appropriate abstention | Mean quality /100 |
|---|---:|---:|---:|---:|---:|
{rows}

These are deliberately demanding questions. A result is partial when useful work is delivered but required evidence or analysis is missing; an honest statement of missing data is not counted as a successful financial reconciliation. The category samples are small, so do not extrapolate these percentages to every stock or user query.

## What the live run adds to the earlier review

| Finding | Evidence and impact | Status |
|---|---|---|
| Broken original-document retrieval | Multiple financial cases return raw-PPT `NoSuchBucket`; credibility cases cannot open raw concall keys. This blocks exact P&L/cash-flow/debt verification. | Observed live; local path/bucket logic supports the diagnosis |
| SQL capability failures despite healthy preflight | Fundamentals/shareholding reference missing `rebal_data_dump_merged`; liquidity references missing `raw_turnover_mean_scaled_in_cr`. | Observed live |
| Broker consensus mixes report vintages | PCBL pooled target 324 versus latest-per-broker 351; WELCORP 1,765 versus 1,842. Historical CMPs cannot establish current upside. | Observed live and consistent with static aggregation logic |
| Duplicate and incomplete event retrieval | PCBL commissioning/results news and FSL Cresta themes repeat. Empty exhaustive-news retrieval has no evidence of complete real-world coverage. | Observed live |
| Historical evidence placed in later timeline buckets | INDUSTOWER Q4 WTT statements with zero future calls appear under Q1 as well; later call progress must be read separately. | Observed live; supports static temporal-filter concern |
| Timeline labels do not capture actual progression | PCBL and FSL timelines say new despite relevant May/April and July/August evidence. | Observed live |
| Numeric basis and extraction conflicts | FSL rounded PAT versus exceptional charges; AUTOAXLES operating revenue/total income and PAT/OCI ambiguity; SHILPAMED competing revenue values. | Observed in processed records; original truth not independently settled |
| Factor-scale mismatch | FSL/WELCORP/SHILPAMED return bucket 5, while skill guidance describes 0–4. | Observed live and in playbooks |
| Incomplete answers even with available evidence | Judge flags omitted per-ton economics, cash recoverability, plant status, relevant news and requested thesis-invalidation conditions. | Respondent/skill problem, separate from source failure |
| Incorrect mode argument and empty-field wording | ACUTAAS_05 asks for undocumented news mode `sql` instead of documented `filter`; its answer mislabels the attempted backend. Two root answers describe empty lists as absent facets. | Respondent errors; strict input validation would help prevent silent mode fall-through |
| Timeouts | Some requests fail around 60 seconds and recover on retry; they also occurred after each responder reduced to serial calls. | Observed; initial cross-agent concurrency is a confound, so no production-capacity claim |

The most useful successes are worth retaining: PCBL's plan-to-commissioning chronology distinguishes promise, dated external confirmation and later call confirmation; FSL's preview turns the BPaaS loss and deal pipeline into quantified follow-up questions. The strongest answers preserve uncertainty and source dates rather than forcing a confident verdict.

## Important static findings that the live sample does not fully measure

The earlier code review identified additional correctness issues. They remain recommendations, but their prevalence must not be represented as an observed failure rate in this 60-case sample:

1. **WTT denominator bias.** The unchanged local function's synthetic 80-met/20-missed fixture returns 50% at `top_k=20`, 56% at 50 and 80% only when enough records are returned. Upstream collective output selects 3–5 examples in each list, so even fetching every summary is not necessarily an exhaustive commitment ledger.
2. **Wrong semantic mapping.** Synthetic calls show planned negative statements classified bullish, N/A neutral statements cautious, and no evidence classified aligned. The implementation uses action tags as sentiment. Upstream consistency is 0–10, high good, while the skill's greater-than-0.7 red rule reverses its interpretation. Fund AUM growth is also incorrectly equated with inflows/stock accumulation in the playbook.
3. **PPT writer/reader metadata mismatch and potential key collisions.** The local producer and reader disagree on slide classification and heading fields; same-company/period/page vector keys do not include document identity. Empty sample searches alone cannot distinguish missing ingestion from each possible filter/schema cause.
4. **Incomplete exact listing and as-of semantics.** Top-k retrieval, inconsistent date fields, timezone boundaries and source-specific timeline filters need deterministic tests and pagination. No exhaustive count should be inferred from a sampled return length.
5. **Broader coverage limits.** Annual-report footnotes, governance/RPT/contingent liabilities, banking/insurance-specific KPIs, complete valuation/scenario modeling and point-in-time estimates were not fully validated here. Sibling repositories contain useful processing components, but they are not automatically available to `/ask`.

See [executable diagnostic counterexamples](static_probe_results.json) and their [read-only probe script](static_probes.py). They execute local function bodies with synthetic retrieval fixtures, **not live company data**, and are excluded from answer scores and live-call statistics.

## Deployment and previous-result comparison

The endpoint exposed **29 tools**; local source defines **31**. `get_source_data` and `get_broker_themes` were absent from the served tool list. There are **25 local skill files**, **21 listed in `/ask`**, and architecture documentation still describing **13 tools/11 skills**. A single versioned registry is needed so reviewers and agents know which contract is actually deployed.

The repository's [19 March tool report](../tool_analysis_report.md) evaluated a different 27-tool local interface, different companies/quarters and a different scoring approach. Its favorable self-scores cannot be averaged with this independent 60-case run. The useful combined conclusion is qualitative: earlier examples showed rich narrative/PPT/WTT content could support a note; this review demonstrates that current deployment, coverage, aggregation and evidence-basis issues still prevent dependable broad analyst coverage. The earlier report's precise WTT ratios should also be revisited under the denominator finding rather than treated as ground truth.

## Reliability diagnostics and limits

The baseline contains **{s['baseline_calls']} tool attempts**, including in-case discovery, preflight/playbook calls and failed attempts. Error classifications: `{json.dumps(s['error_kinds'])}`. “No explicit error” is not the same as useful data or a correct answer. Pre-selection coverage/discovery calls, synthetic probes and post-run diagnostics are excluded from this count. Full per-tool latency and error details are in [tool_summary.csv](tool_summary.csv); exact attempts are in [tool_calls.csv](tool_calls.csv).

{replay_note}

A separately [corrected news-mode diagnostic](correct_news_mode.json) uses the documented `filter` value and returns zero SQL rows. That does not certify zero real-world announcements or complete ingestion. Its result is not credited to the original ACUTAAS_05 answer. This distinction prevents a responder mistake from being reported as a failed documented SQL capability.

Answer factual consistency was checked against the returned processed records and internal arithmetic, not comprehensively against original exchange filings. Direct original-source AWS verification could not proceed with the expired available session; the configured MCP still worked. No credentials are included in the artifacts. Token/cost figures in simulated answers are rough command-rate text proxies, not measured billing or actual model token use.

## Recommended order of work

1. Repair raw-source/SQL contracts and deployment readiness; unify metadata and scales.
2. Correct WTT, sentiment/divergence, temporal and ownership semantics.
3. Add deterministic source listings, normalized financial facts, exact calculations and deduplicated latest-per-broker views.
4. Update `/ask` routing, recovery and final-answer checks to require the evidence each question needs.
5. Re-run these frozen questions using the production client/model, then a held-out, sector-stratified set with original-filing verification.

The [full improvement plan](improvement_plan.md) explains each change, owner layer, reason and acceptance test. The [judge's per-case improvement log](judge_improvements.csv) preserves granular observations, including respondent omissions that infrastructure changes alone will not fix.

The independent agent's [summary](judgments/independent_summary.md) and [final synthesis review](judgments/synthesis_review.md) are also retained. Post-baseline review clarifies that `compute_trend` is documented for search mode only: its absence in a filter-mode response is expected, not a demonstrated backend failure. Together with the ACUTAAS mode correction, these refinements leave the original scores unchanged while correcting failure attribution. [Final integrity checks](validation.json) validate all 60 question/answer/judgment sets, trace paths, score arithmetic and the 12-call ceiling; [baseline hashes](baseline_hashes.json) preserve the saved answers and judgments.
'''
(R/'report.md').write_text(report,encoding='utf-8')
parts=re.split(r'^### (\d+)\. (.+)$',(R/'improvement_plan.md').read_text(encoding='utf-8'),flags=re.M)
items=[]
for i in range(1,len(parts),3):
    number=int(parts[i])
    items.append({'id':f'IMP-{number:02}','priority':'P0' if number<=5 else 'P1' if number<=11 else 'P2','title':parts[i+1],'plan':'improvement_plan.md','detail_markdown':parts[i+2].split('\n## ')[0].strip()})
(R/'improvements.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')
with (R/'change_backlog.csv').open('w',newline='',encoding='utf-8-sig') as file:
    writer=csv.DictWriter(file,fieldnames=['id','priority','title','plan']);writer.writeheader();writer.writerows({key:item[key] for key in writer.fieldnames} for item in items)
print('Report rendered;',n,'judgments;',len(checks),'source files checked; unchanged:',all(x['unchanged'] for x in checks))
