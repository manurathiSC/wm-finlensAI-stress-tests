"""A/B experiment: real candidate tools; optional unregistered generic playbook."""
import sys,os,json,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'backend'))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env')
os.environ.update(AWS_PROFILE='682914319924_WmReadOnlyPermissionSet',AWS_CONFIG_FILE='C:/Users/manur/.aws/config',AWS_SHARED_CREDENTIALS_FILE='C:/Users/manur/.aws/credentials',AWS_EC2_METADATA_DISABLED='true',AWS_DEFAULT_REGION='ap-south-1',PGCONNECT_TIMEOUT='8',PGOPTIONS='-c default_transaction_read_only=on -c statement_timeout=25000')
from app.mcp_server import server as s
if os.environ.get('FINLENS_EXPERIMENT_ARM')=='B':
    base=s.get_skill_playbook
    def playbook(skill_name:str)->str:
        if skill_name=='company-research':
            return (HERE/'company-research.md').read_text(encoding='utf-8')+'\n\n'+(s._SKILLS_DIR/'_output_standards.md').read_text(encoding='utf-8')
        return base(skill_name)
    tool=s.mcp._tool_manager._tools['get_skill_playbook'];tool.fn=playbook
    tool.description+='\ncompany-research: adaptive evidence planning and completion for broad, mixed or uncertain single-company research. Specialists remain available for focused methods.'
    s.mcp._mcp_server.instructions=('For broad, mixed or uncertain single-company research, first load get_skill_playbook("company-research"). For a simple factual question use a focused specialist directly. The generic playbook owns evidence completeness; specialist recipes provide methods and formats, not exhaustive scope. '+s.mcp.instructions)
original=s.mcp._tool_manager.call_tool
async def traced(name,arguments,*args,**kwargs):
    started=time.monotonic()
    try:
        result=await original(name,arguments,*args,**kwargs);record={'name':name,'arguments':arguments,'result':result};return result
    except Exception as exc:
        record={'name':name,'arguments':arguments,'error':str(exc)};raise
    finally:
        record['elapsed_seconds']=round(time.monotonic()-started,3)
        def conv(obj):return obj.model_dump() if hasattr(obj,'model_dump') else str(obj)
        with Path(os.environ['FINLENS_TRACE_FILE']).open('a',encoding='utf-8') as f:f.write(json.dumps(record,default=conv,ensure_ascii=False)+'\n')
s.mcp._tool_manager.call_tool=traced
s.mcp.run(transport='stdio')
