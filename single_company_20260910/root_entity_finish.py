"""Source-gated timeline continuation for entity cases."""
import json
from pathlib import Path
from runner import call
R=Path(__file__).resolve().parent
for ticker,query in [('FSL','healthcare BPaaS wind-down large deals FY27 guidance'),('WELCORP','US Saudi capacity order book commissioning capital spending'),('ACUTAAS','battery semiconductor chemicals CDMO validation production')]:
    case=ticker+'_03'
    if list((R/'calls'/case).glob('*track_over_time.json')):continue
    records=[json.loads(p.read_text(encoding='utf-8')) for p in (R/'calls'/case).glob('*search_across_sources.json')]
    sources={s for d in records for s in d['result'].get('sources_with_results',[])}
    allowed=[]
    if any(s.startswith('concall') for s in sources):allowed.append('concall')
    if 'wtt' in sources:allowed.append('wtt')
    if 'ppt' in sources:allowed.append('ppt')
    if allowed:
        r,p=call(case,'track_over_time',dict(ticker=ticker,query=query,quarters_back=2,sources=allowed,top_k=6))
        print(case,len(json.dumps(r)),str(r)[:100],flush=True)

for c,t,a in [
 ('ACUTAAS_03','get_earnings_data',dict(ticker='ACUTAAS',quarter='Q1',fy='FY27',query='CDMO revenue target semiconductor Indichem commissioning capacity 2000 4000',top_k=8)),
 ('WELCORP_04','track_over_time',dict(ticker='WELCORP',query='guidance commitments capex US Saudi commissioning revenue EBITDA net debt',quarters_back=2,sources=['concall'],top_k=6)),
 ('FSL_04','get_earnings_data',dict(ticker='FSL',quarter='Q1',fy='FY27',query='planned commitments next quarter revenue guidance recoveries large deals ramp',top_k=8)),
]:
    r,p=call(c,t,a)
    print(c,t,len(json.dumps(r)),str(r)[:100],flush=True)
