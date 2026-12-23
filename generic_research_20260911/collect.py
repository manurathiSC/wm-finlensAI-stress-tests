import json,csv,hashlib
from pathlib import Path
OUT=Path(__file__).resolve().parent

def unwrap(value):
    if isinstance(value,list) and len(value)==2 and isinstance(value[1],dict) and 'result' in value[1]:value=value[1]['result']
    if isinstance(value,str):
        try:return json.loads(value)
        except ValueError:return {'text':value}
    return value

rows=[]
for dest in sorted((OUT/'runs_live').glob('*/*')):
    trace=dest/'tools.jsonl';calls=[]
    if trace.exists():
        for line in trace.read_text(encoding='utf-8').splitlines():
            try:calls.append(json.loads(line))
            except ValueError:pass
    result=json.loads((dest/'result.json').read_text(encoding='utf-8')) if (dest/'result.json').exists() else {}
    events=[]
    if (dest/'events.jsonl').exists():
        for line in (dest/'events.jsonl').read_text(encoding='utf-8').splitlines():
            try:events.append(json.loads(line))
            except ValueError:pass
    broker=[r for r in calls if r['name']=='get_broker_data' or (r['name']=='get_source_data' and r['arguments'].get('source')=='broker')]
    broker_evidence=[]
    for r in broker:
        d=unwrap(r.get('result'))
        if isinstance(d,dict):broker_evidence.extend(d.get('reports',[]) or d.get('brokers',[]))
    errors=[]
    for r in calls:
        d=unwrap(r.get('result'))
        if r.get('error') or (isinstance(d,dict) and d.get('error')):errors.append({'tool':r['name'],'arguments':r['arguments'],'error':r.get('error') or d.get('error')})
    row={'arm':dest.parent.name,'case':dest.name,'finished':bool(result),'exit_code':result.get('process_exit'),'answer_present':(dest/'answer.md').exists(),'calls':len(calls),'data_calls':sum(r['name'] not in ('health_check','get_skill_playbook','discover_data') for r in calls),'skills':[r['arguments'].get('skill_name') for r in calls if r['name']=='get_skill_playbook'],'broker_attempted':bool(broker),'broker_reports_retrieved':len(broker_evidence),'source_calls':sum(r['name'] in ('get_source_data','get_raw_document') for r in calls),'tool_errors':errors,'elapsed_seconds':result.get('elapsed_seconds'),'usage':[e.get('usage') for e in events if e.get('type')=='turn.completed'],'non_mcp_actions':[e.get('item',{}).get('type') for e in events if e.get('type')=='item.completed' and e.get('item',{}).get('type') in ('command_execution','file_change','web_search')],'answer_sha256':hashlib.sha256((dest/'answer.md').read_bytes()).hexdigest() if (dest/'answer.md').exists() else None}
    (dest/'metrics.json').write_text(json.dumps(row,indent=2),encoding='utf-8');rows.append(row)
(OUT/'progress.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
for r in rows:print(r['arm'],r['case'],'done' if r['finished'] else 'running','calls',r['calls'],'broker',r['broker_attempted'],'reports',r['broker_reports_retrieved'],'errors',len(r['tool_errors']))
