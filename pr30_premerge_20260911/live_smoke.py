"""Read-only live database verification of the unmerged candidate."""
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import sys
import time

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'backend'))
from dotenv import load_dotenv
load_dotenv(ROOT/'.env')
os.environ['PGCONNECT_TIMEOUT']='8'
os.environ['PGOPTIONS']='-c default_transaction_read_only=on -c statement_timeout=25000'
from app.mcp_server import server as s
from app.mcp_server import pg_quant_client as q
from sqlalchemy import text

records=[]
def run(name,fn,verify=lambda d:True):
    start=time.monotonic()
    try:
        value=fn()
        if isinstance(value,str):value=json.loads(value)
        json.dumps(value,allow_nan=False)
        if isinstance(value,dict) and value.get('error'):raise RuntimeError(str(value['error']))
        assert verify(value),'Response contract failed'
        record={'name':name,'passed':True,'result':value}
    except Exception as exc:
        error=str(exc)
        for key,value in os.environ.items():
            if any(s in key.upper() for s in ('PASSWORD','SECRET','TOKEN','KEY')) and len(value)>5:error=error.replace(value,'[REDACTED]')
        record={'name':name,'passed':False,'error':error}
    record.update(elapsed_seconds=round(time.monotonic()-start,3),checked_at=dt.datetime.now(dt.timezone.utc).isoformat())
    (OUT/(name+'.json')).write_text(json.dumps(record,indent=2,default=str),encoding='utf-8')
    print(name,'PASS' if record['passed'] else 'FAIL',record['elapsed_seconds'],flush=True)
    records.append(record)
    return record.get('result')

schemas=run('schema_probes',lambda:{**s.check_pg_tables(),**s.check_pg_quant_tables(),**s.check_pg_market_tables(),**s.check_pg_mf_tables(),**s.check_pg_news_tables()},lambda d:all(v is None for v in d.values()))
fund=run('fundamentals_RELIANCE',lambda:s.get_fundamentals(ticker='RELIANCE'),lambda d:len(d)==1 and d[0]['field_units']['total_revenue_2026'].startswith('INR ('))
run('shareholding_RELIANCE',lambda:s.get_shareholding_data(ticker='RELIANCE'),lambda d:len(d)==1)
run('eligibility_RELIANCE',lambda:s.get_stock_eligibility(ticker='RELIANCE'),lambda d:len(d)==1 and d[0]['eligibility_complete'] is False and len(d[0]['unavailable_checks'])==3)
run('screen_eligible',lambda:s.screen_stocks(top_n=5,eligibility_filter=True),lambda d:bool(d) and all(r['mf_sdp_check_all_cap']==1 and 'quality_date' in r and 'valuation_date' in r for r in d))
run('liquidity_RELIANCE',lambda:s.get_liquidity_profile(ticker='RELIANCE'),lambda d:abs(d['results']['RELIANCE']['raw_turnover_mean']/1e7-d['results']['RELIANCE']['raw_turnover_mean_scaled_in_cr'])<.000051)
tickers=json.loads((ROOT/'scripts/eval/results/pr30_review_20260911/new_selection.json').read_text())['tickers']
run('fundamentals_12',lambda:s.get_fundamentals(tickers=tickers),lambda d:len(d)==12 and all('field_units' in r for r in d))
run('eligibility_12',lambda:s.get_stock_eligibility(tickers=tickers),lambda d:len(d)==12 and all(not r['eligibility_complete'] for r in d))
if fund:
    day=fund[0]['rebal_date']
    run('historical_valuation_boundary',lambda:s.get_fundamentals(ticker='RELIANCE',rebal_date=day),lambda d:all(not r['valuation_date'] or r['valuation_date']<=day for r in d))
with q._get_engine().connect() as conn:
    statement=f'SELECT {q._FLAG_SQL} FROM (SELECT NULL::numeric AS mcap_rank) b CROSS JOIN (SELECT 3::numeric AS mf_shareholding_pct_t) s CROSS JOIN (SELECT 0.3::numeric AS raw_sdp) n'
    run('eligibility_missing_rank',lambda:q._rows(conn.execute(text(statement))),lambda d:d[0]['mf_sdp_check_all_cap'] is None)
with q._get_engine().connect() as conn:
    fund_id=conn.execute(text('SELECT mf_id FROM mf_nav WHERE nav > 0 LIMIT 1')).scalar()
    last_day=conn.execute(text('SELECT MAX(date) FROM mf_nav WHERE mf_id=:id AND nav > 0'),{'id':fund_id}).scalar()
nav_start=(dt.date.fromisoformat(str(last_day)[:10])-dt.timedelta(days=9)).isoformat()
run('nav_short_history',lambda:s.get_mf_nav(mf_id=fund_id,start_date=nav_start,limit=5),lambda d:bool(d['results']) and all(r.get('return_1y') is None and r.get('return_3m') is None for r in d['results'].values()))
summary={'passed':sum(r['passed'] for r in records),'failed':sum(not r['passed'] for r in records),'mode':'unmerged local MCP functions; live read-only PostgreSQL','checks':[{'name':r['name'],'passed':r['passed']} for r in records],
         'hashes':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'backend/app/mcp_server').glob('*.py')}}
(OUT/'live_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print('Total',summary['passed'],'passed',summary['failed'],'failed',flush=True)
sys.exit(bool(summary['failed']))
