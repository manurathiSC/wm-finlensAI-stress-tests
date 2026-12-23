"""Candidate MCP with replayed source storage; never presented as live S3 validation."""
import json,sys,os,re,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
CACHE=ROOT/'scripts/eval/results/pr30_review_20260911'
sys.path.insert(0,str(ROOT/'backend'))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env')
os.environ['PGOPTIONS']='-c default_transaction_read_only=on -c statement_timeout=15000'
os.environ['PGCONNECT_TIMEOUT']='5'
from app.mcp_server import server as s

# Reconstruct storage inputs only from recorded tool evidence. Object identifiers
# explicitly say REPLAY: the recording did not retain the original object key.
objects={};texts={};runs=[]
for file in CACHE.glob('coverage_*_ppt*.json'):
    rec=json.loads(file.read_text(encoding='utf-8'));args=rec.get('arguments',{});doc=rec.get('result',{}).get('presentation')
    if not isinstance(doc,dict) or not doc:continue
    t,q,fy=(args.get(k) for k in ('ticker','quarter','fy'))
    if not all((t,q,fy)):continue
    key=f'{s.S3_SOURCE_PREFIX_PPT}/{t}/{q}{fy}/PPT_REPLAY_{file.stem}.json'
    objects[key]=doc
for file in CACHE.glob('coverage_*_concall*.json'):
    rec=json.loads(file.read_text(encoding='utf-8'));args=rec.get('arguments',{});data=rec.get('result',{})
    t,q,fy=(args.get(k) for k in ('ticker','quarter','fy'))
    run=data.get('run_name')
    if not all((t,q,fy,run)):continue
    runs.append({'ticker':t,'quarter':q,'fy':fy,'run_name':run})
    prefix=f'{s.S3_SOURCE_PREFIX}/{t}/{q}{fy}'
    objects[f'{prefix}/TTMetaData_{run}.json']={'broadcast_time':data.get('broadcast_date')}
    if data.get('summary'):texts[f'{prefix}/OverallSummary_{run}.txt']=data['summary']
    if data.get('wtt'):objects[f'{prefix}/WTT_{run}.json']=data['wtt']

# All 31 candidate tool schemas remain advertised. Storage listing/reads replay
# documents; semantic vectors deliberately report unavailable (not empty data).
s.list_s3_prefix=lambda bucket,prefix,**kw:[k for k in list(objects)+list(texts) if k.startswith(prefix)]
s.list_s3_runs=lambda *a,**kw:copy.deepcopy(runs)
s.get_s3_object=lambda bucket,key:copy.deepcopy(objects.get(key))
s.get_s3_text=lambda bucket,key:texts.get(key)
def unavailable(*a,**kw):
    raise RuntimeError('Replay test: vector service is unavailable; no inference about real-world source coverage is valid.')
s.query_indexes=unavailable
s._wtt_ledger=unavailable
# Do not let a health preflight trigger real AWS calls in replay mode.
s.check_health=lambda:{'openai_configured':True,'aws_ok':False,'aws_error':'Replay mode: source documents are recorded; vector service unavailable.'}
# Trace exact candidate MCP dispatch independently of model output truncation.
original=s.mcp._tool_manager.call_tool
async def traced(name,arguments,*args,**kwargs):
    try:
        result=await original(name,arguments,*args,**kwargs)
        record={'name':name,'arguments':arguments,'result':result}
        return result
    except Exception as exc:
        record={'name':name,'arguments':arguments,'error':str(exc)}
        raise
    finally:
        with Path(os.environ['FINLENS_TRACE_FILE']).open('a',encoding='utf-8') as f:f.write(json.dumps(record,default=str,ensure_ascii=False)+'\n')
s.mcp._tool_manager.call_tool=traced
s.mcp.run(transport='stdio')
