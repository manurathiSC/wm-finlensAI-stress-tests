import subprocess,json,sys,time,os
from pathlib import Path
OUT=Path(__file__).resolve().parent
cases=json.loads((OUT/'questions.json').read_text(encoding='utf-8'))
for case in cases:
    if len(sys.argv)>1 and case['id'] not in sys.argv[1:]:continue
    key=case['id']
    if (OUT/f'{key}_result.json').exists():continue
    args=['C:/Users/manur/AppData/Roaming/npm/claude.cmd','-p',case['question'],'--strict-mcp-config','--mcp-config',str(OUT/f'{key}_mcp.json'),'--disable-slash-commands','--tools','','--allowedTools','mcp__finlens__*','--permission-mode','dontAsk','--no-session-persistence','--output-format','stream-json','--verbose','--max-budget-usd','3','--settings','{"disableAllHooks":true}','--system-prompt','You are a financial research assistant. Answer the user using the connected MCP server. Follow its instructions. Cite evidence and dates, distinguish facts from assumptions, and state material gaps. The research as-of date is 2026-09-11.']
    start=time.monotonic()
    with (OUT/f'{key}_stream.jsonl').open('w',encoding='utf-8') as stdout,(OUT/f'{key}_stderr.log').open('w',encoding='utf-8') as stderr:
        proc=subprocess.run(args,cwd=OUT,stdout=stdout,stderr=stderr,timeout=420,encoding='utf-8')
    events=[]
    for line in (OUT/f'{key}_stream.jsonl').read_text(encoding='utf-8').splitlines():
        try:events.append(json.loads(line))
        except ValueError:pass
    result=next((e for e in reversed(events) if e.get('type')=='result'),{})
    result.update(case_id=key,question=case['question'],elapsed_seconds=round(time.monotonic()-start,2),process_exit=proc.returncode,data_mode='recorded source documents; candidate MCP implementation; vector service unavailable')
    (OUT/f'{key}_result.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    (OUT/f'{key}_answer.md').write_text(result.get('result','No final answer.'),encoding='utf-8')
    print(key,'exit',proc.returncode,'result',result.get('subtype'),'seconds',result['elapsed_seconds'],flush=True)
