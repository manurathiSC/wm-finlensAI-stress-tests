"""Unmodified candidate MCP functions over stdio, using live read-only backends."""
import os,sys,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(ROOT/'backend'))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env')
os.environ.update(AWS_PROFILE='682914319924_WmReadOnlyPermissionSet',AWS_CONFIG_FILE='C:/Users/manur/.aws/config',AWS_SHARED_CREDENTIALS_FILE='C:/Users/manur/.aws/credentials',AWS_EC2_METADATA_DISABLED='true',AWS_DEFAULT_REGION='ap-south-1',PGCONNECT_TIMEOUT='8',PGOPTIONS='-c default_transaction_read_only=on -c statement_timeout=25000')
from app.mcp_server import server as s
original=s.mcp._tool_manager.call_tool
async def traced(name,arguments,*args,**kwargs):
    start=time.monotonic()
    try:
        result=await original(name,arguments,*args,**kwargs)
        record={'name':name,'arguments':arguments,'result':result}
        return result
    except Exception as exc:
        record={'name':name,'arguments':arguments,'error':str(exc)}
        raise
    finally:
        record['elapsed_seconds']=round(time.monotonic()-start,3)
        def convert(obj):return obj.model_dump() if hasattr(obj,'model_dump') else str(obj)
        with Path(os.environ['FINLENS_TRACE_FILE']).open('a',encoding='utf-8') as f:f.write(json.dumps(record,default=convert,ensure_ascii=False)+'\n')
s.mcp._tool_manager.call_tool=traced
s.mcp.run(transport='stdio')
