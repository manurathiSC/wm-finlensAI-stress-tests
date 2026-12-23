"""Synthetic contract checks against the actual PR functions; no AWS calls."""
import json
from unittest.mock import patch, MagicMock
from probe import ROOT, OUT, save, run
from app.mcp_server import server as s, pg_mf_client as mf

checks=[]
def check(name, expected, observed, passed, kind='synthetic'):
    checks.append(dict(id=name,kind=kind,expected=expected,observed=observed,passed=bool(passed)))
    print(name,'PASS' if passed else 'FAIL',flush=True)

def divergence(chunks, news):
    calls=[]
    def query(q,indexes,filters,top_k,**kw):
        calls.append(dict(indexes=indexes,filters=filters))
        if s.S3_VECTOR_INDEX_CHUNKS in indexes:return chunks
        if s.S3_VECTOR_INDEX_NEWS in indexes:return news
        return []
    with patch.object(s,'query_indexes',side_effect=query):
        result=json.loads(s.analyze_divergence('TEST','Q1','FY27'))
    return result,calls

d,_=divergence([{'tag':'P','sentiment':'negative'}],[])
check('D01_empty_news','insufficient_data',d,d['divergence']['overall_signal']=='insufficient_data')
check('D02_action_is_not_sentiment','cautious despite P action tag',d['management_tone'],d['management_tone']['label']=='cautious')
d,_=divergence([{'tag':'N','sentiment':'positive'}],[{'theme_name':'Demand','date':'2026-08-01'}])
check('D03_unscored_news','insufficient_data when news has no sentiment measurements',d,d['divergence']['overall_signal']=='insufficient_data')
d,calls=divergence([{'tag':'P','sentiment':'positive'}],[{'positive':0.9,'negative':0.1,'date':'2024-01-01'}])
check('D04_stale_news','exclude news outside the requested quarter/comparison window',{'result':d,'filters':calls},d['divergence']['overall_signal']=='insufficient_data')

ledger={'total':40,'capped':False,'not_yet_assessable':5,'insufficient_evidence':4}
def credibility(met_count,missed_count,k):
    def query(q,indexes,filters,top_k,**kw):
        n=met_count if filters.get('doc_type')=='cv_met' else missed_count
        return [{'text':'Selected material commitment example'} for _ in range(min(n,top_k))]
    with patch.object(s,'query_indexes',side_effect=query),patch.object(s,'_wtt_ledger',return_value=ledger):
        return json.loads(s.get_credibility_data('TEST',content=['scorecard'],top_k=k))['scorecard']
d=credibility(30,4,20)
check('W01_capped_lists','delivery_rate null',d,d['delivery_rate'] is None)
d=credibility(3,3,50)
check('W02_editorial_lists','no population delivery rate from 3-5 selected upstream examples',d,d['delivery_rate'] is None)

reports=[{'broker_name':'House A','date_of_recommendation':'2026-04-01','target_price':100}, {'broker_name':' house  a ','date_of_recommendation':'2026-08-01','target_price':200}]
latest,old=s._latest_per_broker(reports)
check('B01_latest_per_house','one house, latest TP 200',{'latest':latest,'superseded':old},len(latest)==1 and latest[0]['target_price']==200)
ranked=[{'broker_name':'House A','date_of_recommendation':'2026-04-01','target_price':100} for _ in range(20)]+[{'broker_name':'House A','date_of_recommendation':'2026-08-01','target_price':200}]
def broker_query(q,indexes,filters,top_k,**kw):
    return ranked[:top_k] if filters.get('chunk_type')=='recommendation' else []
with patch.object(s,'query_indexes',side_effect=broker_query):
    d=json.loads(s.get_broker_data(ticker='TEST',since_date='2026-03-11',top_k=20))
check('B02_dedupe_before_truncation','latest report already fetched must determine TP 200',d,d.get('consensus',{}).get('avg_target_price')==200)
with patch.object(s,'query_indexes',side_effect=RuntimeError('upstream unavailable')):
    d=json.loads(s.get_broker_data(ticker='TEST'))
check('B03_broker_error_visibility','an explicit upstream error, not empty coverage',d,bool(d.get('error')))

run_name='TEST_Q1FY27_abc123'
seen=[]
def get_object(bucket,key):
    seen.append(key)
    return [] if '/Q1FY27/' in key else None
with patch.object(s,'list_s3_runs',return_value=[{'run_name':run_name,'quarter':'Q1','fy':'FY27'}]),patch.object(s,'get_s3_object',side_effect=get_object),patch.object(s,'get_s3_text',return_value='Known summary'):
    old=json.loads(s.get_raw_document('TEST','Q1','FY27','concall'))
    new=json.loads(s.get_source_data('concall','TEST','Q1','FY27',facets=['summary']))
check('RAW01_alias','legacy alias reaches the correct source path',{'legacy':old,'replacement':new,'requested_keys':seen},'error' not in old)

rows=[{'mf_id':'TEST','date':'2026-09-10','nav':110.,'aum':1000.},{'mf_id':'TEST','date':'2026-09-01','nav':100.,'aum':900.}]
with patch.object(mf,'_get_engine',return_value=MagicMock()),patch.object(mf,'_rows',return_value=rows):
    d=mf.query_mf_nav(['TEST'],None,None,10,True)['TEST']
check('NAV01_short_history','null 1M/3M/6M/1Y returns when only 9 days exist',d,all(d.get(k) is None for k in ('return_1m','return_3m','return_6m','return_1y')))

skills=ROOT/'backend/app/mcp_server/skills'
bad={}
for name in ['quant-profile','conviction-check','risk-screen','sector-scan','adaptive-sector-report','dc-theme-portfolio-report']:
    lines=[{'line':i,'text':line} for i,line in enumerate((skills/(name+'.md')).read_text(encoding='utf-8').splitlines(),1) if '/4' in line and ('ucket' in line or 'Quant' in line or 'X/4' in line or 'B<N>/4' in line)]
    if lines:bad[name]=lines
check('SK01_bucket_templates','all quintile output denominators are 5',bad,not bad,'static contract')
text=(skills/'narrative-divergence.md').read_text(encoding='utf-8')
check('SK02_divergence_contract','playbook uses positive_ratio/negative_ratio and action_mix',{'references_removed_fields':('P_ratio' in text or 'N_ratio' in text)},'P_ratio' not in text and 'N_ratio' not in text,'static contract')
text=(skills/'risk-screen.md').read_text(encoding='utf-8')
check('SK03_eligibility_contract','removed flags explicitly unavailable, not requested as returned fields',{'extract_line':[x for x in text.splitlines() if 'Extract: ptt_fail' in x]},'Extract: ptt_fail' not in text,'static contract')
save('contract_tests',{'checks':checks,'passed':sum(c['passed'] for c in checks),'failed':sum(not c['passed'] for c in checks)})
