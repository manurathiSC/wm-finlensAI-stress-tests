"""Generate responder-only prompts and separate coverage-aware judging criteria."""
import json
from probe import ROOT, OUT, save

coverage=json.loads((OUT/'coverage_summary.json').read_text())
templates=[
 ('revenue','What was {t}\'s consolidated revenue in Q4 FY26?',['quick-lookup'],['Quarter-specific revenue','Accounting basis','Currency and scale','Primary evidence locator'],['quarter_financials']),
 ('financial','Why did {t}\'s profitability change in its latest reported quarter?',['financial-deep-dive','quick-lookup'],['Correct latest available quarter','Profit and margin comparators','Quantified drivers where available','One-offs separated from recurring drivers'],['recent_concall']),
 ('ownership','Have mutual funds increased their ownership of {t}?',['smart-money','quick-lookup'],['Current and prior ownership percentages','Percentage-point change','Ownership quarter and snapshot date','No inference from fund AUM alone'],['shareholding']),
 ('eligibility','Does {t} pass our institutional investability checks?',['risk-screen'],['Surveillance status and date','Liquidity and lookback','Supported eligibility checks','Unavailable PTT/pledge-percentile/ROE gates explicitly unresolved'],['eligibility','liquidity','surveillance']),
 ('recent','Catch me up on {t}. What has changed recently?',['latest-update'],['Recent source dates','Material developments','Earnings implications distinguished from source facts','Separate call/news/broker availability'],['recent_concall','news','broker']),
 ('credibility','Has {t} delivered what management promised since March?',['credibility-audit','entity-tracker'],['Dated promises and subsequent evidence','Pending versus missed versus insufficient evidence','No delivery rate from selected summary examples','Quote material deviation assessments'],['recent_wtt']),
 ('brokers','Where do brokers now stand on {t}?',['broker-view'],['Latest eligible dated report per broker','Target range and rating distribution','Shared catalysts and disagreements','Superseded reports separated; retrieval coverage disclosed'],['broker']),
 ('event','How did {t} react to its latest results?',['earnings-reaction'],['Verified actual announcement date and timing','Trading-session event window','Stock and benchmark returns using same dates','No causal attribution from price movement alone'],['event_date','stock_prices','index_prices']),
]
extras=[
 [('profile','Where does {t} earn its revenue?',['company-profile'],['Segment/geography data with period and basis'],['presentation']),('quant','How do {t}\'s quality and momentum compare?',['quant-profile','quick-lookup'],['Both scores, dates and percentiles','Buckets out of five'],['factor_scores'])],
 [('divergence','Is the recent news on {t} consistent with management\'s outlook?',['narrative-divergence'],['Explicit comparison dates','Both sides have scored evidence','No news means unassessable, not aligned'],['recent_concall','news']),('preview','What should I watch in {t}\'s next results?',['earnings-preview'],['Evidence-based watchpoints','Outstanding commitments','Forecasts separated from reported results','No invented announcement date'],['recent_concall','broker'])],
 [('price','What did {t} close at on 4 September 2026?',['price-context','quick-lookup'],['Exact dated close and source','No substitution with latest quote'],['stock_prices']),('momentum','Has {t} beaten NIFTY 50 over the past three months?',['price-momentum'],['Matched start/end trading dates','Stock return, benchmark return, percentage-point excess return'],['stock_prices','index_prices'])],
 [('entity','Has {t}\'s capacity expansion progressed since its May update?',['entity-tracker'],['Resolve the specific disclosed project; clarify if ambiguous','Chronological claims and quantified progress','No invented project or commissioning date'],['recent_concall','presentation']),('valuation','Is {t}\'s forward valuation supported by its earnings outlook?',['conviction-check','financial-deep-dive','broker-view'],['Dated price and forecast EPS','Explicit forecast fiscal year','Ratios and units reconciled','Risks and unavailable forecast data'],['fundamentals','broker','recent_concall'])],
]
cases=[]
for i,c in enumerate(coverage):
    t=c['ticker']
    for j,(kind,question,routes,requirements,sources) in enumerate(templates+extras[i%len(extras)],1):
        required_probes=[]
        for source in sources:
            if source=='recent_concall':state='verified' if c['q1_summary'] or c['q4_summary'] else 'not_verified'
            elif source=='presentation':state='Q4FY26_only_verified' if c['q4_ppt'] else 'not_verified'
            elif source=='recent_wtt':state='Q4FY26_raw_assessments_verified' if c['q4_raw_wtt'] else 'not_verified_for_recent_window'
            elif source=='quarter_financials':state='Q4FY26_PPT_available_metric_must_be_checked' if c['q4_ppt'] else 'fallback_needs_verification'
            elif source in ['shareholding','eligibility','liquidity','surveillance','factor_scores','fundamentals']:state='batch_response_available_check_ticker_and_fields'
            else:state='not_yet_probed'
            required_probes.append({'source':source,'coverage':state})
        cases.append({'id':f'NEW_{t}_{j:02d}','ticker':t,'question':question.format(t=t),'kind':kind,'acceptable_routes':routes,'required_deliverables':requirements,'coverage_gates':required_probes,'as_of':'2026-09-11','source_window_start':'2026-03-11','execution_status':'prepared_not_answered','notes':'Coverage verification and tool probes are not a completed ask-agent run. Do not expose route or judging criteria to the responder.'})

save('question_bank',cases)
save('responder_prompts',[{k:c[k] for k in ['id','question','as_of','source_window_start']} for c in cases])
lines=['# New single-company stress questions','', '120 prompts across 12 randomly selected companies. Prepared, not yet run as a complete ask-agent benchmark. Reference date: 11 September 2026; primary disclosures must be from 11 March through 11 September 2026. Older comparators are allowed only when clearly identified inside a recent disclosure.','', 'Feed only responder_prompts.json to the responder. question_bank.json contains separate expected routes, required outputs and coverage gates.','']
for c in cases:lines.extend([f"- **{c['id']}** {c['question']}"])
(OUT/'questions.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
save('benchmark_manifest',{'historical_questions':60,'new_questions':len(cases),'new_tickers':[r['ticker'] for r in coverage],'selection_seed':20260911,'source_window':['2026-03-11','2026-09-11'],'new_full_agent_answers_executed':0,'historical_role':'failure inventory and regression inputs; not a calibrated quality baseline','new_role':'routing, coverage-aware single-company answers, and cross-layer checks','required_execution':['record source commit, hosted build, tool schemas, prompt and playbook hashes','coverage-gate each requested source and quarter','run identical prompts on pinned old and new builds with identical model/settings','do not manually assign the expected route to the responder','save every tool argument, result, error, latency and selected route','judge blinded to build and prior grades using required-deliverable gates','report coverage and answer completeness separately; do not fold abstentions into resolved answers']})
print('Prepared',len(cases),'new prompts; full ask-agent answers executed: 0')
