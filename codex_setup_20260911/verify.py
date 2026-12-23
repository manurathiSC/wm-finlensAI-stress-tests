import asyncio,json,os,subprocess,tomllib,winreg
from pathlib import Path
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
OUT=Path(__file__).resolve().parent
config=tomllib.loads(Path('C:/Users/manur/.codex/config.toml').read_text(encoding='utf-8'))['mcp_servers']['finlens']
with winreg.OpenKey(winreg.HKEY_CURRENT_USER,'Environment') as key:token=winreg.QueryValueEx(key,'FINLENS_MCP_KEY')[0]
os.environ['FINLENS_MCP_KEY']=token
result=subprocess.run(['C:/Users/manur/AppData/Roaming/npm/codex.cmd','mcp','get','finlens','--json'],capture_output=True,text=True,encoding='utf-8')
if result.returncode:raise RuntimeError('Codex MCP configuration check failed')
displayed=json.loads(result.stdout);print('Codex CLI recognizes FinLens configuration')
async def main():
    async with streamablehttp_client(config['url'],headers={'x-mcp-key':token},timeout=30,sse_read_timeout=120) as (read,write,_):
        async with ClientSession(read,write) as session:
            init=await session.initialize();listed=await session.list_tools()
            health=await session.call_tool('health_check',{})
            playbook=await session.call_tool('get_skill_playbook',{'skill_name':'financial-deep-dive'})
            texts=[b.text for b in health.content if getattr(b,'type',None)=='text']
            health_data=json.loads(texts[0]) if texts else {}
            report={'initialized':True,'tool_count':len(listed.tools),'tool_names':[t.name for t in listed.tools],'server_instructions_present':bool(init.instructions),'health_tool_error':bool(health.isError),'health_status':health_data.get('status'),'health':health_data,'playbook_loaded':not playbook.isError and any('get_source_data' in getattr(b,'text','') or 'get_raw_document' in getattr(b,'text','') for b in playbook.content),'deployment':'existing UTIL image, not uncommitted candidate'}
            (OUT/'connection_result.json').write_text(json.dumps(report,indent=2,default=str),encoding='utf-8')
            print('MCP initialize: OK; tools:',len(listed.tools),'health:',health_data.get('status'),'playbook loaded:',report['playbook_loaded'])
asyncio.run(main())
