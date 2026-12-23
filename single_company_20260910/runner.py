"""Read-only live MCP calls for this evaluation; no application modifications."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

ROOT = Path(__file__).resolve().parents[4]
RUN = Path(__file__).resolve().parent

def call(case, tool, args):
    config = json.loads((ROOT / '.mcp.json').read_text(encoding='utf-8'))['mcpServers']['ConcallSearch']
    env = os.environ.copy()
    env.update(MCP_STAGING_URL=config['url'], MCP_STAGING_KEY=config['headers']['x-mcp-key'], PYTHONIOENCODING='utf-8')
    started = dt.datetime.now(dt.timezone.utc).isoformat()
    t = time.monotonic()
    try:
        p = subprocess.run([sys.executable, str(ROOT/'claudeSupport/call_tool.py'), tool, json.dumps(args)], cwd=ROOT, env=env, capture_output=True, text=True, encoding='utf-8', timeout=75)
        raw, stderr, rc = p.stdout, p.stderr, p.returncode
    except subprocess.TimeoutExpired:
        raw, stderr, rc = json.dumps({'error':'evaluation wrapper timed out at 75 seconds'}), '', 124
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = raw
    record = {'case_id':case,'tool':tool,'arguments':args,'started_at':started,'elapsed_seconds':round(time.monotonic()-t,3),'exit_code':rc,'raw_response':raw,'stderr':stderr,'result':result}
    dest = RUN/'calls'/case
    dest.mkdir(exist_ok=True,parents=True)
    path = dest/(started.replace(':','').replace('.','')+'_'+uuid.uuid4().hex[:6]+'_'+tool+'.json')
    path.write_text(json.dumps(record,ensure_ascii=False,indent=2),encoding='utf-8')
    return result, path

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    p=argparse.ArgumentParser()
    p.add_argument('case');p.add_argument('tool');p.add_argument('arguments',nargs='?',default='{}');p.add_argument('--max-chars',type=int,default=24000)
    a=p.parse_args();result,path=call(a.case,a.tool,json.loads(a.arguments))
    print('TRACE:',path)
    rendered=json.dumps(result,ensure_ascii=False,indent=2)
    print(rendered[:a.max_chars])
    if len(rendered)>a.max_chars:print('DISPLAY TRUNCATED; read complete result from trace file. Total characters:',len(rendered))
