"""Hosted source coverage only. This does not execute PR #30 on the host."""
import concurrent.futures
import json
import random
import sys
import httpx
from probe import ROOT, OUT, run, save

entry=json.loads((ROOT/'.mcp.json').read_text(encoding='utf-8'))['mcpServers']['ConcallSearch']
def call(name,args):
    response=httpx.post(entry['url'],headers={**entry['headers'],'Content-Type':'application/json','Accept':'application/json, text/event-stream'},json={'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':name,'arguments':args}},timeout=45,follow_redirects=True)
    response.raise_for_status()
    try:data=response.json()
    except ValueError:data=[json.loads(x[6:]) for x in response.text.splitlines() if x.startswith('data: ')][-1]
    if 'error' in data:return {'transport_error':data['error']}
    result=data.get('result',{})
    texts=[x['text'] for x in result.get('content',[]) if x.get('type')=='text']
    if not texts:return result
    try:out=json.loads(texts[0])
    except ValueError:out={'text':texts[0]}
    if result.get('isError'):return {'tool_error':out}
    return out

def discover():
    run('coverage_ppt_universe',lambda:call('discover_data',{'source':'ppt'}))

def verify():
    data=json.loads((OUT/'coverage_ppt_universe.json').read_text(encoding='utf-8'))['result']
    runs=data.get('concall_runs',[])
    eligible=sorted(set(r['ticker'] for r in runs if r.get('quarter')=='Q1' and r.get('fy')=='FY27') & set(data.get('ppt_available',[])))
    rng=random.Random(20260911)
    tickers=rng.sample(eligible,min(12,len(eligible)))
    save('new_selection',{'seed':20260911,'rule':'random sample from Q1FY27 concall tickers with any PPT source files; recent PPT and WTT still require verification','eligible_count':len(eligible),'tickers':tickers})
    print('selected',tickers,flush=True)
    tasks=[]
    for ticker in tickers:
        tasks.extend([
            (f'coverage_{ticker}_ppt','get_source_data',{'source':'ppt','ticker':ticker,'quarter':'Q1','fy':'FY27'}),
            (f'coverage_{ticker}_concall','get_source_data',{'source':'concall','ticker':ticker,'quarter':'Q1','fy':'FY27','facets':['summary','wtt']}),
            (f'coverage_{ticker}_wtt','filter_vectors',{'source':'wtt','ticker':ticker,'fy':'FY27','doc_type':'wtt_action','top_k':2}),
        ])
    def work(job):
        key,tool,args=job
        record=run(key,lambda:call(tool,args))
        record.update(tool=tool,arguments=args,execution_mode='hosted pre-PR source-coverage check')
        save(key,record)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(work,tasks))

def prior_quarter():
    tickers=json.loads((OUT/'new_selection.json').read_text())['tickers']
    tasks=[]
    for ticker in tickers:
        tasks.extend([
            (f'coverage_{ticker}_ppt_Q4','get_source_data',{'source':'ppt','ticker':ticker,'quarter':'Q4','fy':'FY26'}),
            (f'coverage_{ticker}_concall_Q4','get_source_data',{'source':'concall','ticker':ticker,'quarter':'Q4','fy':'FY26','facets':['summary','wtt']}),
            (f'coverage_{ticker}_wtt_corrected','filter_vectors',{'source':'concall','ticker':ticker,'fy':'FY26','doc_type':'wtt_action','top_k':2}),
        ])
    def work(job):
        key,tool,args=job
        record=run(key,lambda:call(tool,args))
        record.update(tool=tool,arguments=args,execution_mode='hosted pre-PR source-coverage check')
        save(key,record)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(work,tasks))

if __name__=='__main__':
    {'discover':discover,'verify':verify,'prior_quarter':prior_quarter}[sys.argv[1]]()
