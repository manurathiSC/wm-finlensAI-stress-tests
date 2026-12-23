from runner import call
from pathlib import Path
import json,sys
sys.stdout.reconfigure(encoding='utf-8')
def invoke(c,t,a):
 r,p=call(c,t,a)
 def quota(o):
  if isinstance(o,dict):
   return any((k in ['error','message','detail'] and ('429' in str(v) or 'quota' in str(v).lower())) or quota(v) for k,v in o.items())
  if isinstance(o,list):return any(quota(v) for v in o)
  return False
 if quota(r):raise SystemExit('QUOTA STOP '+c+' '+t)
 print(c,t,p.name)
 return r
def read(c,t):
 p=sorted((Path(__file__).parent/'calls'/c).glob('*_'+t+'.json'))[-1];return json.loads(p.read_text(encoding='utf-8'))['result']
def show(r):
 if isinstance(r,list):
  for v in r:show(v)
 elif isinstance(r,dict):
  print(json.dumps({k:v for k,v in r.items() if not isinstance(v,(dict,list)) and k not in ['score','investment_hypothesis','run_name','doc_id','broadcast_date_ts','date_of_recommendation_ts','sid','exchange','target_price_currency','created_at','source_pdf']},ensure_ascii=False))
  for k,v in r.items():
   if isinstance(v,(dict,list)):print(k);show(v)
 else:print(r)
if __name__=='__main__':
 for c,t,a in json.loads(sys.argv[1]):show(invoke(c,t,a))

def save(c,skills,parse,body,notes=None,status='completed'):
 root=Path(__file__).parent
 q=next(x for x in json.loads((root/'questions.json').read_text()) if x['case_id']==c)
 traces=sorted((root/'calls'/c).glob('*.json'));lines=['---','Skill: '+', '.join(skills),'Why: '+parse,'Flow:'];inputchars=20000
 def vals(o,keys):
  out=[]
  if isinstance(o,dict):
   for k,v in o.items():
    if k in keys:out.extend(v if isinstance(v,list) else [v])
    else:out+=vals(v,keys)
  elif isinstance(o,list):
   for v in o:out+=vals(v,keys)
  return sorted(set(str(v) for v in out))
 def count(o):
  if isinstance(o,list):return len(o)
  if isinstance(o,dict):
   arrays=[len(v) for k,v in o.items() if isinstance(v,list)]
   return sum(arrays) if arrays else (0 if o.get('error') else 1)
  return 1
 for i,p in enumerate(traces,1):
  r=json.loads(p.read_text(encoding='utf-8'));raw=r['raw_response'];inputchars+=len(raw)
  ix=', '.join(vals(r['result'],['index','indexes'])) or 'not exposed in response';bu=', '.join(vals(r['result'],['bucket','buckets'])) or 'not exposed in response'
  lines += [f"  {i}. {r['tool']} '{json.dumps(r['arguments'],ensure_ascii=False)}'",f"     intent: {r['tool'].replace('_',' ')} for the parsed question",f'     indexes: {ix}',f'     buckets: {bu}',f"     returned: {count(r['result'])} result items / ~{round(len(raw)/4)} tokens"]
 inp=inputchars/4;out=len(body)/4;cost=inp*3/1e6+out*15/1e6
 lines += [f'Total calls: {len(traces)}',f'Estimated cost: ~${cost:.2f} [input ~{inp/1000:.1f}k tokens × $3/1M + output ~{out/1000:.1f}k tokens × $15/1M | ±50%]. Input includes estimated system/history overhead; result count is top-level returned items (nested details excluded).']
 result=dict(case_id=c,question=q['question'],parse=parse,selected_skills=skills,answer_markdown='Parse: '+parse+'\n\n'+body+'\n\n'+'\n'.join(lines),status=status,trace_files=[str(p.relative_to(root)) for p in traces],notes=notes or [])
 (root/'answers').mkdir(exist_ok=True);(root/'answers'/f'{c}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print('SAVED',c)

