import os,sys,json,time,subprocess,tomllib
from datetime import datetime, timezone
from pathlib import Path
OUT=Path(__file__).resolve().parent
cases={c['id']:c for c in json.loads((OUT/'questions.json').read_text(encoding='utf-8'))}
model=tomllib.loads(Path('C:/Users/manur/.codex/config.toml').read_text(encoding='utf-8')).get('model')
arm=sys.argv[1]
for cid in sys.argv[2:]:
    case=cases[cid];dest=OUT/os.environ.get('FINLENS_RUN_GROUP','runs_live')/arm/cid;dest.mkdir(parents=True,exist_ok=True)
    if (dest/'result.json').exists():print(arm,cid,'already recorded',flush=True);continue
    env=os.environ.copy();env['FINLENS_EXPERIMENT_ARM']=arm;env['FINLENS_TRACE_FILE']=str(dest/'tools.jsonl')
    cmd=[str(OUT/'cli/node_modules/.bin/codex.cmd'),'exec','--ignore-user-config','--sandbox','read-only','--skip-git-repo-check','--ephemeral','--json','--color','never','-C',str(dest),'-o',str(dest/'answer.md')]
    if model:cmd+=['--model',model]
    for key,value in {'mcp_servers.finlens_eval.command':sys.executable.replace('\\','/'),'mcp_servers.finlens_eval.args':['-u',str(OUT/'candidate_stdio.py').replace('\\','/')],'mcp_servers.finlens_eval.startup_timeout_sec':30,'mcp_servers.finlens_eval.tool_timeout_sec':120,'mcp_servers.finlens_eval.default_tools_approval_mode':'approve','mcp_servers.finlens_eval.env.FINLENS_EXPERIMENT_ARM':arm,'mcp_servers.finlens_eval.env.FINLENS_TRACE_FILE':str(dest/'tools.jsonl'),'mcp_servers.finlens_eval.env.PYTHONIOENCODING':'utf-8'}.items():cmd+=['-c',key+'='+json.dumps(value)]
    cmd+=['-']
    prompt='Answer this financial research question using the FinLens MCP tools. Follow the MCP server instructions. Do not inspect local files, run shell commands, browse the web, or change files. Return the answer in the conversation with evidence citations and material gaps. As-of date: '+case['as_of']+'.\n\n'+case['question']
    started_at=datetime.now(timezone.utc).isoformat();started=time.monotonic();timed_out=False
    with (dest/'events.jsonl').open('w',encoding='utf-8') as stdout,(dest/'stderr.log').open('w',encoding='utf-8') as stderr:
        try:proc=subprocess.run(cmd,input=prompt,env=env,stdout=stdout,stderr=stderr,encoding='utf-8',timeout=600,creationflags=subprocess.CREATE_NO_WINDOW);code=proc.returncode
        except subprocess.TimeoutExpired:timed_out=True;code=-1
    record={'case_id':cid,'arm':arm,'question':case['question'],'requested_model':model,'elapsed_seconds':round(time.monotonic()-started,2),'process_exit':code,'timed_out':timed_out,'answer_present':(dest/'answer.md').exists(),'mode':'native Codex CLI; local MCP candidate; live read-only backends'}
    record['started_at']=started_at;record['finished_at']=datetime.now(timezone.utc).isoformat();record['run_group']=dest.parent.parent.name
    (dest/'result.json').write_text(json.dumps(record,indent=2),encoding='utf-8');print(arm,cid,'exit',code,'answer',record['answer_present'],'seconds',record['elapsed_seconds'],flush=True)
