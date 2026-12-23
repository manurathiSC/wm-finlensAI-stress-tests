import ast
import hashlib
import json
import re
import subprocess
from probe import ROOT, OUT, run, save, snapshot
from app.mcp_server.pg_news_client import check_pg_news_tables

run('pg_news_schema_f0cd179',check_pg_news_tables)
read=lambda name:json.loads((OUT/(name+'.json')).read_text(encoding='utf-8'))
checks=[]
def check(name,ok,evidence):checks.append({'id':name,'passed':bool(ok),'evidence':evidence})

for path in OUT.glob('batch_*.json'):
    data=json.loads(path.read_text())
    check(path.stem+'_execution',data['execution']=='OK' and not (isinstance(data.get('result'),dict) and data['result'].get('error')),{'file':path.name})
    check(path.stem+'_finite_json',not re.search(r'(?<![\w"])(?:NaN|Infinity|-Infinity)(?![\w"])',path.read_text()),{'file':path.name})
liq=read('batch_get_liquidity_profile')['result']['results']
check('liquidity_conversion_12',all(abs(r['raw_turnover_mean']/1e7-r['raw_turnover_mean_scaled_in_cr'])<0.000051 for r in liq.values()),{'tickers':len(liq)})
shares=read('batch_get_shareholding_data')['result']
assessed=[r for r in shares if all(r.get(k) is not None for k in ['mf_shareholding_pct_t','mf_shareholding_pct_t_minus_1','mf_shareholding_pct_abs_change'])]
check('ownership_delta_arithmetic',all(abs((r['mf_shareholding_pct_t']-r['mf_shareholding_pct_t_minus_1'])-r['mf_shareholding_pct_abs_change'])<0.00001 for r in assessed),{'tickers':len(assessed)})
factors=read('batch_get_factor_scores')['result']
buckets=[f['bucket'] for r in factors.values() for f in r.get('factors',{}).values() if f.get('bucket') is not None]
check('factor_bucket_bounds',all(1<=b<=5 for b in buckets),{'observations':len(buckets)})

funds=read('batch_get_fundamentals')['result']
poly=next(r for r in funds if r['ticker']=='POLYCAB')
chart=read('coverage_POLYCAB_ppt_Q4')['result']['presentation']['page 4']['charts'][0]
ppt_million=float(next(v['value'] for v in chart['values'] if v['label']=='FY26').replace(',',''))
unit_evidence={'ticker':'POLYCAB','database_revenue':poly['total_revenue_2026'],'database_snapshot':poly['rebal_date'],'ppt_revenue_million':ppt_million,'ppt_source':'coverage_POLYCAB_ppt_Q4.json, page 4, FY26 consolidated','correct_database_crore':poly['total_revenue_2026']/1e7,'correct_ppt_crore':ppt_million/10,'tool_contract':'Revenue/profit values are in INR crores where applicable.'}
check('fundamentals_declared_crore_units',abs(poly['total_revenue_2026']-ppt_million/10)<1,unit_evidence)
save('financial_unit_evidence',unit_evidence)

source=ROOT/'backend/app/mcp_server/server.py'
git=['git','-c',f'safe.directory={ROOT.as_posix()}']
old=subprocess.check_output(git+['show','8cf6e93:backend/app/mcp_server/server.py'],cwd=ROOT).decode('utf-8')
new=source.read_text(encoding='utf-8')
functions=lambda text:{n.name:ast.dump(n,include_attributes=False) for n in ast.parse(text).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
a,b=functions(old),functions(new)
changed=[k for k in set(a)|set(b) if a.get(k)!=b.get(k)]
check('concurrent_change_scope',changed==['health_check'],{'functions_changed_since_8cf6e93':changed,'explanation':'Another actor committed f0cd179 during review; only health_check and new pg_news schema probe changed.'})

strip=lambda text:re.sub(r'\A---\n.*?\n---\n\n?','',text,count=1,flags=re.S)
skills=ROOT/'backend/app/mcp_server/skills'
standards=strip((skills/'_output_standards.md').read_text(encoding='utf-8')).strip()
descs=json.loads((ROOT/'claude-plugin/skill_descriptions.json').read_text(encoding='utf-8'))
marketplace=ROOT/'claude-plugin/marketplace/plugins/finlens'
plugin_checks=[]
for f in skills.glob('*.md'):
    if f.name.startswith('_'):continue
    path=marketplace/'skills'/f.stem/'SKILL.md'
    expected=strip(f.read_text(encoding='utf-8')).rstrip()+'\n\n---\n\n'+standards+'\n'
    actual=strip(path.read_text(encoding='utf-8')) if path.exists() else ''
    plugin_checks.append({'skill':f.stem,'description_exists':f.stem in descs,'bundle_matches_source':actual==expected})
save('plugin_consistency',{'source_manifest_version':json.loads((ROOT/'claude-plugin/plugin.json').read_text())['version'],'bundle_manifest_version':json.loads((marketplace/'.claude-plugin/plugin.json').read_text())['version'],'scope':'existing unpacked marketplace; no rebuild, zip validation, or publication performed','skills':plugin_checks})

save('validation',{'checks':checks,'passed':sum(c['passed'] for c in checks),'failed':sum(not c['passed'] for c in checks),'final_commit':subprocess.check_output(git+['rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'new_agent_answers':0,'initial_hashes_file':'source_hashes_before.json','final_hashes_file':'source_hashes_final.json'})
save('source_hashes_final',snapshot())
print('Validation',sum(c['passed'] for c in checks),'passed',sum(not c['passed'] for c in checks),'failed')
print('Plugin mismatches',[c['skill'] for c in plugin_checks if not c['bundle_matches_source']])
print('Batch rows',len(funds),len(shares),len(liq),'factor observations',len(buckets))
