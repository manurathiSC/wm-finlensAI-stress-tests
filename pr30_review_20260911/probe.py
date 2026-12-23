"""Read-only PR review probes. Writes evidence only beside this script."""
import datetime as dt
import hashlib
import importlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'backend'))
from dotenv import load_dotenv
load_dotenv(ROOT / '.env')
os.environ['PGCONNECT_TIMEOUT'] = '8'
os.environ['PGOPTIONS'] = '-c default_transaction_read_only=on -c statement_timeout=25000'
from app.mcp_server import config

def save(name, value):
    (OUT / (name + '.json')).write_text(json.dumps(value, indent=2, default=str), encoding='utf-8')

def clean(error):
    message = str(error)
    for key, value in os.environ.items():
        if any(s in key.upper() for s in ('PASSWORD', 'SECRET', 'TOKEN', 'KEY')) and len(value) > 5:
            message = message.replace(value, '[REDACTED]')
    return message

def run(name, fn):
    start = time.monotonic()
    try:
        data = fn()
        record = {'execution': 'OK', 'result': data}
    except Exception as exc:
        record = {'execution': 'ERROR', 'error_type': type(exc).__name__, 'error': clean(exc)}
    record.update(elapsed_seconds=round(time.monotonic()-start, 3), checked_at=dt.datetime.now(dt.timezone.utc).isoformat())
    save(name, record)
    print(name, record['execution'], record['elapsed_seconds'], flush=True)
    if record['execution'] == 'ERROR':
        print(record['error'][:500], flush=True)
    return record

def snapshot():
    paths = list((ROOT/'backend/app/mcp_server').rglob('*.py')) + list((ROOT/'backend/app/mcp_server/skills').glob('*.md'))
    paths += [ROOT/'.claude/commands/ask.md', ROOT/'scripts/eval/system_prompt.md']
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}

def local():
    save('source_hashes_before', snapshot())
    commit = subprocess.check_output(['git','-c',f'safe.directory={ROOT.as_posix()}','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    save('local_build', {'commit':commit,'mode':'local PR code, live read-only PostgreSQL','date':dt.date.today().isoformat()})
    conn = run('database_connectivity', lambda: socket.create_connection((config.PG_PRICE_HOST, int(config.PG_PRICE_PORT)), timeout=8).close())
    if conn['execution'] != 'OK':
        return
    modules = {}
    for name, probe in [('pg_client','check_pg_tables'),('pg_quant_client','check_pg_quant_tables'),('pg_market_client','check_pg_market_tables'),('pg_mf_client','check_pg_mf_tables')]:
        mod = importlib.import_module('app.mcp_server.'+name)
        modules[name] = mod
        record = run(name+'_schema', getattr(mod, probe))
        if record['execution'] == 'OK':
            for table, error in record['result'].items():
                print(' ', table, 'OK' if not error else clean(error)[:350], flush=True)
    q, m = modules['pg_quant_client'], modules['pg_market_client']
    jobs = [
        ('fundamentals_RELIANCE', lambda:q.query_rebal_fundamentals(['RELIANCE'])),
        ('shareholding_RELIANCE', lambda:q.query_shareholding_data(['RELIANCE'])),
        ('eligibility_RELIANCE', lambda:q.query_stock_eligibility(['RELIANCE'])),
        ('screen_top5', lambda:q.query_screen_stocks(top_n=5)),
        ('screen_eligible', lambda:q.query_screen_stocks(eligibility_filter=True,top_n=5)),
        ('liquidity_RELIANCE', lambda:m.query_liquidity_profile(['RELIANCE'])),
        ('fundamentals_unknown', lambda:q.query_rebal_fundamentals(['ZZZ_NOT_A_STOCK'])),
        ('shareholding_past', lambda:q.query_shareholding_data(['RELIANCE'],rebal_date='2026-03-12')),
        ('screen_past', lambda:q.query_screen_stocks(top_n=5,rebal_date='2026-03-12')),
    ]
    for name, fn in jobs:
        run(name, fn)
    save('source_hashes_after', snapshot())

def hosted():
    import httpx
    entry=json.loads((ROOT/'.mcp.json').read_text(encoding='utf-8'))['mcpServers']['ConcallSearch']
    url=entry['url']
    save('hosted_target', {'url':url,'mode':'deployed HTTP MCP; not evidence of PR deployment'})
    def request(method, params):
        response=httpx.post(url,headers={**entry['headers'],'Content-Type':'application/json','Accept':'application/json, text/event-stream'},json={'jsonrpc':'2.0','id':1,'method':method,'params':params},timeout=45,follow_redirects=True)
        response.raise_for_status()
        try:
            return response.json()
        except ValueError:
            return [json.loads(line[6:]) for line in response.text.splitlines() if line.startswith('data: ')][-1]
    record=run('hosted_tools_list', lambda:request('tools/list',{}))
    if record['execution']=='OK':
        print('tool_count', len(record['result'].get('result',{}).get('tools',[])),flush=True)
        run('hosted_health',lambda:request('tools/call',{'name':'health_check','arguments':{}}))

def local_tools():
    from app.mcp_server import server
    for name,args in [
        ('get_fundamentals',{'ticker':'RELIANCE'}),
        ('get_shareholding_data',{'ticker':'RELIANCE'}),
        ('get_stock_eligibility',{'ticker':'RELIANCE'}),
        ('screen_stocks',{'top_n':5}),
        ('get_liquidity_profile',{'ticker':'RELIANCE'}),
        ('health_check',{}),
        ('discover_data',{'ticker':'RELIANCE'}),
    ]:
        record=run('local_tool_'+name,lambda n=name,a=args:json.loads(getattr(server,n)(**a)))
        if record['execution']=='OK':
            data=record['result']
            print(str(data)[:500],flush=True)

def aws():
    from app.mcp_server import server
    run('local_aws_health',lambda:json.loads(server.health_check()))
    run('local_aws_discovery',lambda:json.loads(server.discover_data(ticker='RELIANCE')))

def batch():
    from app.mcp_server import server, pg_quant_client as q
    from sqlalchemy import text
    tickers=json.loads((OUT/'new_selection.json').read_text())['tickers']
    for name in ['get_fundamentals','get_shareholding_data','get_stock_eligibility','get_liquidity_profile','get_factor_scores','get_stock_technicals','get_surveillance_status']:
        run('batch_'+name,lambda n=name:json.loads(getattr(server,n)(tickers=tickers)))
    with q._get_engine().connect() as conn:
        dates=[str(r[0]) for r in conn.execute(text('SELECT DISTINCT rebal_date FROM rebal_data_bank WHERE ticker=:t ORDER BY rebal_date DESC LIMIT 2'),{'t':'RELIANCE'})]
    if len(dates)>1:
        run('fundamentals_historical',lambda:json.loads(server.get_fundamentals(ticker='RELIANCE',rebal_date=dates[1])))
        save('historical_request',{'ticker':'RELIANCE','rebal_date':dates[1]})
    with q._get_engine().connect() as conn:
        # Exercise the actual PR flag expression with missing-rank input; no writes.
        flag_sql=f'SELECT {q._FLAG_SQL} FROM (SELECT NULL::numeric AS mcap_rank) b CROSS JOIN (SELECT 3::numeric AS mf_shareholding_pct_t) s CROSS JOIN (SELECT 0.3::numeric AS raw_sdp) n'
        run('eligibility_missing_rank',lambda:q._rows(conn.execute(text(flag_sql))))
    save('source_hashes_after',snapshot())

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    {'local':local,'hosted':hosted,'local_tools':local_tools,'aws':aws,'batch':batch}[sys.argv[1]]()
