import csv
from probe import ROOT,OUT

updates={
'IMP-01':('partly_fixed','Live SQL paths and schema probes pass; legacy raw-document compatibility still fails. Hosted endpoint is not proven to contain PR30.','Implement compatibility or explicit migration; deploy and verify build identity after fixes.','local_tool_*.json; RAW01; hosted_health.json'),
'IMP-02':('open','Unit labels and renamed fields still conflict between returned data and consumers.','Version schemas with units, source IDs, dates, null/error semantics; validate writer-reader-playbook contracts.','financial_unit_evidence.json; SK02; SK03'),
'IMP-03':('partly_fixed','Cap guard passes; selected upstream examples still produce a population delivery rate.','Use a commitment outcome ledger or withhold the rate across all aggregators.','W01; W02; independent_review.md'),
'IMP-04':('partly_fixed','Action/sentiment distinction and empty-news guard pass; unscored and stale news can still establish alignment.','Require dated usable evidence; update consumers and remaining unsupported verdict rules.','D01-D04; SK01-SK03'),
'IMP-05':('open','Broker retrieval failures still become empty coverage. Harness distinguishes completed calls from inner errors.','Return per-source failure/absence/unsupported states and preserve retries and provenance.','B03; coverage trace files'),
'IMP-06':('open','Any PPT history does not mean current-quarter PPT; SAIL discovered Q1 run has no returned summary.','Create company-quarter-source catalog with ingestion state, publication dates and deterministic pagination.','coverage_summary.csv'),
'IMP-07':('partly_fixed','Snapshot dates and broker date awareness improved; divergence lacks an explicit comparison window.','Enforce as-of boundaries, separate fiscal and publication dates, expose dates for all joined factors.','D04; batch_get_factor_scores.json; batch_get_fundamentals.json'),
'IMP-08':('open','Live raw rupees are labelled crore; accounting-basis instructions alone cannot normalize facts.','Define per-metric units and reported/estimate/basis metadata; reconcile source tables.','financial_unit_evidence.json'),
'IMP-09':('partly_fixed','Latest-per-house helper works; display truncation discards fetched latest reports.','Deduplicate before limits, disclose candidate completeness, maintain report IDs and selected dates.','B01; B02'),
'IMP-10':('not_retested_not_fixed_in_diff','No relevant timeline implementation change in reviewed diff; previous transition/quarter findings remain open.','Run prior entity/timeline regressions with stable entity IDs and quarter-specific evidence.','historical improvement_plan.md; reviewed PR diff'),
'IMP-11':('partly_fixed','Trading-session guidance and proxy disclosure improved; broadcast filing is still used as results event.','Retrieve actual announcement timestamp or provide a clearly limited alternative.','backend/app/mcp_server/skills/earnings-reaction.md'),
'IMP-12':('partly_fixed','Schema probes and tool counts improved; plugin bodies match sources; consumer semantics still drift.','Generate/validate the tool-to-skill contract and record deployed build, prompt and plugin versions.','plugin_consistency.json; SK01-SK03; pg_news_schema_f0cd179.json'),
'IMP-13':('not_retested','Coverage requirements are now explicit in the benchmark; production call-budget behavior not rerun.','Use evidence/completion requirements with escalation budgets and typed stopping states.','question_bank.json; benchmark_manifest.json'),
'IMP-14':('partly_fixed','Accounting basis and AUM guidance improved; prior judge completeness was miscalibrated.','Require deliverable gates, blinded judging, answer/question hashes and separate completeness from safe abstention.','independent_review.md; historical_question_integrity.json'),
'IMP-15':('defer_until_contracts_ready','More skill names do not solve missing recent data, unsupported units or incomplete evidence.','Prioritize demonstrated single-company workflows; admit each skill only with data and output contracts.','coverage_summary.csv; questions.md'),
}
old=ROOT/'scripts/eval/results/single_company_20260910/change_backlog.csv'
with old.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
out=[]
for row in rows:
    state,why,action,evidence=updates[row['id']]
    out.append({'original_id':row['id'],'original_priority':row['priority'],'recommendation':row['title'],'current_status':state,'review_evidence':why,'recommended_next_change':action,'evidence_files':evidence})
with (OUT/'combined_backlog.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
print('Mapped',len(out),'historical recommendations to current evidence; historical results preserved.')
