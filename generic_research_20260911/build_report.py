import json
from pathlib import Path
from collections import Counter

BASE = Path(__file__).resolve().parent
audit = json.loads((BASE / 'run_audit.json').read_text(encoding='utf-8'))
rows = audit['runs']
assert len(rows) == 20 and all(r['completed'] for r in rows), 'Finish all planned pilot/repeat runs first.'
assert all(r['judgment'] for r in rows), 'Every run needs an independent judgment.'
cases = {c['id']: c for c in json.loads((BASE / 'judge_cases.json').read_text())}
topics = {
    'G01': 'POLYCAB investment brief', 'G02': 'Tata Power investment memo',
    'G03': 'Waaree investment view', 'G04': 'DLF investment case',
    'G05': 'POLYCAB quarterly revenue', 'G06': 'POLYCAB margin reconciliation',
    'G07': 'Tata Power segment mix', 'G08': 'POLYCAB broker EPS and assumptions',
    'G09': 'Waaree dated promises/outcomes', 'G10': 'POLYCAB earnings reaction',
    'G11': 'DLF complete quarterly statements', 'G12': 'Waaree historical cutoff',
    'G13': 'Management-only exclusion control',
}
lines = ['# Generic company-research stress test — 11 September 2026', '',
'''**Recommendation: retain the generic skill as an experimental planning layer beside the specialists. It catches the missing-broker problem, but these results do not establish reliable tool selection or complete answers across the system. Fix the documented planning, provenance and availability defects before making it the default.**

The refreshed embedding key passed a live vector lookup. Earlier authentication-failure runs were retained separately. Post-refresh runs also exposed discovery/client timeouts; “post-refresh” does not mean every dependency was healthy.

Across all 20 executions, including baseline, outage and repeated questions, the independent outcomes were **6 resolved, 12 partial and 2 integration-blocked**. Within the 13-question candidate pilot, 4 were resolved and 9 partial. These counts are not a production accuracy rate: source coverage, outages and planning defects have different causes. The logs contain 10 client timeout failures and 8 runs with embedding-authentication failures; these categories must not be pooled into a routing score.

## What actually ran

- **13 pilot questions across four companies:** POLYCAB, TATAPOWER, WAAREERTL and DLF.
- **20 native Codex executions in total:** 13 candidate pilot runs, two existing-system comparisons, four post-refresh matched reruns, and one additional fact-lookup repeat. A process producing an answer is not counted as a resolved financial question.
- Actual MCP calls and live read-only S3, vector and SQL data, using the user-approved Codex/OpenAI destination. No `/ask` command or hardcoded per-question tool sequence was used.
- Base commit `61e94be91c6d43fb7303fde9d37ffb9f187504d0`, 31 real tool implementations, 24 existing specialists; isolated Codex CLI 0.154.0 and the user-configured `gpt-6-astra` model.
- Arm A used existing instructions/specialists. Arm B added the experimental `company-research` playbook and entry instructions; production tool functions were identical. The production tool module, prototype, question set and candidate wrapper retained their frozen hashes.
- An independent agent reviewed answers against actual returned evidence, including arithmetic, dates, source gaps and tool failures. Responder prompts did not contain evaluator requirements. The reviewer knew arm labels, so this is **independent review, not a fully blinded study**.
- The earlier **120 questions across 12 companies remain prepared, not executed**. An additional **48 holdout prompts** now cover broad implicit investment scope, explicit exclusions and historical cutoffs. These are also unexecuted. They must not be included in success counts.

## What the matched tests establish

In both the outage and post-refresh POLYCAB brief comparisons, the existing `company-brief` made **no broker retrieval attempt**. After the key refresh, discovery returned broker coverage successfully and the omission persisted. That separates the routing/skill defect from the authentication failure.

The generic candidate attempted broker evidence in all four broad pilot questions. POLYCAB, Tata Power and DLF supplied brokerage research; Waaree did not yield usable broker reports. Attempting the appropriate source does not make unavailable evidence complete.

In the post-refresh POLYCAB comparison, the generic answer used the seven-house retrieved broker set, dated EPS/price valuation and September SQL news. It still correctly remained partial because important source and current-report gaps persisted. The existing answer remained partial and omitted broker retrieval and usable valuation.

The fact-lookup controls do not support an efficiency win. Both outage answers returned the correct ₹8,864.5 crore, but the candidate used an extra source detour. One post-refresh existing-system run made no MCP calls and declared tools unavailable. Its separate repeat recorded a discovery timeout and a pending playbook request, again with no source evidence. These failures remain in the record.

## Candidate pilot results

“Partial” can reflect coverage gaps, an answer/planning defect, or both; the linked judgments distinguish them. Client attempts include failed calls. Server trace completion alone is not used as the attempt count.
''',
    '| Case | Question | Client tool attempts | Broker attempted | Independent outcome |',
    '|---|---|---:|---|---|']
for r in rows:
    if r['group'] != 'runs_live' or r['arm'] != 'B':
        continue
    label = r['resolution'].replace('_', ' ')
    lines.append(f"| {r['case']} | {topics[r['case']]} | {r['client_tool_attempts']} | {'Yes' if r['broker_attempted'] else 'No'} | [{label}]({r['judgment'].replace(chr(92), '/')}) |")
lines += ['', '## Comparison and repeat records', '',
          '| Stratum / arm | Case | Client tool attempts | Independent outcome |',
          '|---|---|---:|---|']
for r in rows:
    if r['group'] == 'runs_live' and r['arm'] == 'B':
        continue
    lines.append(f"| {r['group']} / {r['arm']} | {r['case']} | {r['client_tool_attempts']} | [{r['resolution'].replace('_', ' ')}]({r['judgment'].replace(chr(92), '/')}) |")
lines += ['', '''## Improvements supported by this test

| Priority | Layer | Observed issue | Recommended change |
|---|---|---|---|
| High | Planning and specialist | Broad existing briefs omit brokers even with working discovery | Add a required-evidence checklist to the generic planner **and** repair direct company-brief entry; preserve explicit exclusions |
| High | Tool/skill contract | Candidate outage briefs fail semantic news and skip working SQL news | Make dated-news filter mode explicit, align the signature/docs, and define dependency-specific fallbacks |
| High | Date provenance | Waaree promise review calls April 24/July 30 filing dates the call dates; Main documents show April 17/July 23 | Return event/publication/ingestion dates separately; retrieve event evidence for dated promises and historical analysis |
| High | Runtime and integration | Discovery hits the 120-second client deadline; a repeat stalls before even a playbook returns | Bound upstream calls, instrument dependency latency, avoid synchronous I/O blocking dispatch and test cancellation/recovery |
| Medium | Broker aggregation | DLF gives two votes to Motilal Oswal name variants | Canonicalize proven house aliases before latest-report selection and consensus; retain distinct desks unless equivalence is established |
| Medium | Snapshot retrieval | Empty exact-date fundamentals are retried or treated as the end of retrieval | Support explicit latest-on-or-before semantics with dates and bounded fallback; never introduce future snapshots |
| Medium | Health reporting | A nonempty embedding key is reported as configured/healthy despite 401 | Distinguish configured from verified and expose an optional/cached live embedding probe |
| Medium | Planning efficiency | Successful complete-source calls are repeated without obtaining new evidence | Reuse documents within the question; make one component own the call budget and prioritize mandatory evidence |
| Medium | Consumer consistency | company-brief still says empty divergence flags mean aligned | Remove the contradiction and align server instructions, skills, repository guidance and packaged artifacts |
| Medium | Retrieval coverage | Latest-per-house, complete statements and original event timestamps are not always available | Expand the dated document catalog/source coverage; preserve partial outcomes instead of inferring completeness from retrieval success |
| Medium | Source fallback | DLF statement request stops without trying broker reports demonstrated available in another case | Use eligible secondary tables for clearly labelled partial detail, while retaining the gap in original complete statements |

See [the integration and change plan](integration_recommendation.md) for implementation placement, rationale and release gates.

## Direct source documents: did they help?

Yes. The independent review verified POLYCAB’s margin bridge from complete presentation/call evidence, Tata Power’s segment mix including eliminations and exceptional losses, and POLYCAB’s broker EPS/target assumptions with conflicting source figures explicitly retained. The management-only control honored the excluded broker, valuation, price and recommendation scope.

These runs used complete **processed S3 JSON/text documents**, not original PDFs. They demonstrate source-document escalation, not original-PDF inspection. The requested complete DLF statements were not obtained, and the earnings release timestamp was not verified. DLF's missing presentation does not prove all-source statement absence: its statement answer missed available broker reports that could add secondary P&L detail, although these cannot establish all original quarterly statements. A source artifact marked complete does not imply every requested financial statement or every original page exists.

## How the generic skill should sit beside existing skills

Use the **same IDE agent** throughout. Focused questions enter an appropriate specialist directly. Broad or mixed questions load `company-research`, establish required evidence, use specialist methods and MCP tools as needed, then check completeness before answering. Do not run every specialist or recursively route back into the planner. `/ask` remains optional.

The generic layer owns scope and completion. Specialists retain accounting, broker, credibility and event-timing expertise. Explicit user exclusions override broad defaults. Fix direct specialist entry too: adding a planner cannot repair users who still enter an incomplete company-brief directly.

Before promotion, freeze a revised candidate and rerun matched healthy-dependency, exclusion, numerical, missing-source and historical tests. Then execute the 120 focused questions plus the 48 broader holdouts, adding multi-turn follow-ups and repeats. Gate on required deliverables, temporal correctness and unsupported claims, not a preferred tool sequence or an averaged score that rewards abstention as resolution.

## How this relates to earlier results

The earlier [PR30 changes summary](../../../../PR30_CHANGES_SUMMARY.md) records 45 regression tests, 11 live database checks and direct-source retrieval checks. Those establish code contracts and individual tool operation; they did not establish autonomous tool selection. Its working-tree/deployment wording was written earlier and is historical; this experiment records its own base commit.

This pilot adds native question-to-tool-to-answer evidence. It confirms that source/contract repairs help detailed analysis, while exposing omissions, date confusion, duplicate broker identities, wasted calls and runtime availability problems beyond those checks. The historical 60-answer scores remain a failure inventory, not a calibrated numerical baseline. No aggregate “before/after quality improvement” is claimed across incompatible runs.

## Reproducibility and limits

Use [run_audit.json](run_audit.json), [the frozen manifest](experiment_manifest.json), [provenance updates](provenance_update.json), [the rubric](independent_rubric.md), [pilot questions](questions.json), [the independent synthesis](independent_final_synthesis.md), and the per-run answer/event/source files. Judge requirements were stored separately from responder prompts. The 48 new prompts and their execution status are recorded in [holdout_manifest.json](holdout_manifest.json).

This is a small pilot on live data without frozen backend snapshots or repeated sampling sufficient for statistical claims. Initial CLI-version and permission preflights are excluded from the 20 runs. Authentication outages, client timeouts, expected missing documents and planner defects are kept distinct. The tracer has a cancellation-handling limitation; client events are retained as the authoritative record of attempts and delivered failures. The runner was changed only to separate run directories and record timestamps; prompts and behavior stayed frozen.

**No production code, production playbook or served MCP configuration was changed by this experiment. The generic skill is not installed in the hosted server. No merge, deployment, publication or push was performed.** Evaluation scripts, prompts, traces, judgments and this report are local artifacts.
''']
(BASE / 'REPORT.md').write_text('\n'.join(lines), encoding='utf-8')
print('Report written; independent outcomes:', dict(Counter(r['resolution'] for r in rows)))
