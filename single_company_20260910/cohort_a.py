import json
from pathlib import Path

RUN=Path(__file__).resolve().parent

def save(case, parse, skills, body, status='completed', notes=None):
    question=next(q['question'] for q in json.loads((RUN/'questions.json').read_text()) if q['case_id']==case)
    files=sorted((RUN/'calls'/case).glob('*.json'))
    rows=[json.loads(p.read_text(encoding='utf-8')) for p in files]
    def fields(value, names):
        found=[]
        if isinstance(value,dict):
            for k,v in value.items():
                if k in names: found.extend(v if isinstance(v,list) else [v])
                else: found.extend(fields(v,names))
        elif isinstance(value,list):
            for v in value: found.extend(fields(v,names))
        return list(dict.fromkeys(map(str,found)))
    def count(value):
        if isinstance(value,list): return len(value)
        if isinstance(value,dict):
            for k in ['total_results','count','fund_count']:
                if isinstance(value.get(k),int): return value[k]
            return sum(len(v) for v in value.values() if isinstance(v,list))
        return 1 if value else 0
    flow=[]
    intents={'health_check':'verify service prerequisites','get_skill_playbook':'load deployed routing playbook','get_raw_document':'retrieve complete source disclosure','get_earnings_data':'retrieve management evidence','get_news_data':'retrieve dated news evidence','get_broker_data':'retrieve broker recommendations and estimates','get_presentation_data':'cross-check presentation metrics','track_over_time':'track guidance and outcomes over time','get_credibility_data':'assess commitment delivery','search_across_sources':'discover cross-source entity evidence','get_mf_holdings':'inspect mutual-fund ownership snapshots','get_factor_scores':'inspect factor observations','get_stock_technicals':'inspect technical observations','get_surveillance_status':'check surveillance','get_liquidity_profile':'inspect trading liquidity','analyze_divergence':'compare management and market narratives','discover_data':'establish available source periods'}
    for i,r in enumerate(rows,1):
        result=r['result'];idx=fields(result,['index','indexes']);buckets=fields(result,['bucket','buckets'])
        flow.append(f"{i}. `{r['tool']}` `{json.dumps(r['arguments'],ensure_ascii=False)}`\n   - intent: {intents.get(r['tool'],'retrieve requested evidence')}\n   - indexes: {', '.join(idx) or 'not exposed in response'}; buckets: {', '.join(buckets) or 'not exposed in response'}\n   - returned: {count(result)} result items / ~{round(len(r['raw_response'])/4):,} tokens")
    inp=round(6500+sum(len(r['raw_response'])/4 for r in rows));out=round((len(body)+sum(map(len,flow)))/4);cost=inp*3/1e6+out*15/1e6
    answer=f"Parse: {parse}\nSelected skill(s): {', '.join(skills)}.\n\n{body}\n\n---\nSkill: {', '.join(skills)}\nWhy: {parse}\nFlow:\n"+'\n'.join(flow)+f"\nTotal calls: {len(rows)}\nEstimated cost: ~${cost:.2f} [input ~{inp/1000:.1f}k tokens × $3/1M + output ~{out/1000:.1f}k tokens × $15/1M | ±50%; self-estimated context]."
    data={'case_id':case,'question':question,'parse':parse,'selected_skills':skills,'answer_markdown':answer,'status':status,'trace_files':[str(p.relative_to(RUN)) for p in files],'notes':notes or []}
    dest=RUN/'answers'/f'{case}.json';dest.parent.mkdir(exist_ok=True);dest.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');print(dest)
