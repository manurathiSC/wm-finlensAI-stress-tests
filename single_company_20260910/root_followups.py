"""Bounded, serial evaluation calls; no application mutations."""
import json
from runner import call

def run(c,t,a):
    r,p=call(c,t,a)
    print(c,t,len(json.dumps(r)),str(r)[:120],flush=True)
    return r

for ticker,query in [('PCBL','specialty carbon black Mundra acetylene capacity commissioning'),('FSL','healthcare BPaaS wind-down large deals FY27 guidance'),('WELCORP','US Saudi capacity order book commissioning capital spending'),('ACUTAAS','battery semiconductor chemicals CDMO validation production')]:
    c=ticker+'_03'
    r=run(c,'search_across_sources',dict(ticker=ticker,query=query,top_k=4))
    sources=r.get('sources_with_results',[]) if isinstance(r,dict) else []
    if sources:
        permitted=[s for s in ['concall','wtt','ppt'] if s in sources]
        if permitted:run(c,'track_over_time',dict(ticker=ticker,query=query,quarters_back=2,sources=permitted,top_k=6))
        if 'wtt' in sources:run(c,'get_credibility_data',dict(ticker=ticker,query=query,content=['commitments'],top_k=30))
    elif isinstance(r,dict) and r.get('error'):
        run(c,'track_over_time',dict(ticker=ticker,query=query,quarters_back=2,sources=['concall'],top_k=6))

run('WELCORP_01','get_earnings_data',dict(ticker='WELCORP',since_date='2026-03-10',content=['summary','themes_positive','themes_negative']))
run('FSL_04','search_across_sources',dict(ticker='FSL',query='key themes risks challenges',quarters_back=2,top_k=4))
run('FSL_04','get_broker_data',dict(ticker='FSL',quarter='Q1',fy='FY27'))
run('WELCORP_04','get_earnings_data',dict(ticker='WELCORP',since_date='2026-03-10',content=['summary','actions_planned','actions_executed'],top_k=20))
run('WELCORP_05','get_broker_data',dict(ticker='WELCORP',quarter='Q1',fy='FY27'))
run('WELCORP_05','get_fundamentals',dict(ticker='WELCORP'))
run('WELCORP_05','get_raw_document',dict(ticker='WELCORP',quarter='Q1',fy='FY27',source='ppt',section='tables'))
run('ACUTAAS_04','get_earnings_data',dict(ticker='ACUTAAS',quarter='Q1',fy='FY27',content=['summary']))
run('ACUTAAS_05','get_news_data',dict(ticker='ACUTAAS',date_from='2026-08-01',date_to='2026-09-10',mode='sql',top_k=100))
