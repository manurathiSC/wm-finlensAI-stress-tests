"""Execute unchanged function bodies with synthetic in-memory retrieval fixtures.

These are diagnostic counterexamples, not live data or analyst answer cases.
No application imports, credentials, network calls or mutations are required.
"""
import ast
import hashlib
import json
from pathlib import Path
from typing import Optional

R=Path(__file__).resolve().parent
source=R.parents[3]/'backend/app/mcp_server/server.py'
text=source.read_text(encoding='utf-8')
tree=ast.parse(text)
def function(name,query):
    node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name==name)
    node.decorator_list=[]
    env={'Optional':Optional,'json':json,'_build_filters':lambda **kw:{k:v for k,v in kw.items() if v is not None},'query_indexes':query}
    for key in ['WTT','SUMMARIES','THEMES','CHUNKS','NEWS']:env['S3_VECTOR_INDEX_'+key]=key
    env['S3_VECTOR_BUCKET_NEWS']='synthetic-news'
    exec(compile(ast.Module(body=[node],type_ignores=[]),str(source),'exec'),env)
    return env[name]

def wtt_query(q,indexes,filters,top_k,**kw):
    n=80 if filters.get('doc_type')=='cv_met' else 20
    return [{'id':str(i)} for i in range(min(n,top_k))]
wtt=function('get_credibility_data',wtt_query)
out={'scope':'Synthetic fixtures executing unchanged local function bodies; not deployed data','source_file':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'wtt_true_met':80,'wtt_true_missed':20,'wtt_true_rate':0.8,'wtt_by_top_k':{}}
for k in [10,20,50,100,200]:out['wtt_by_top_k'][str(k)]=json.loads(wtt('SYNTHETIC',content=['scorecard'],top_k=k))['scorecard']

out['divergence_counterexamples']={}
for label,rows in [('no_evidence',[]),('planned_negative',[{'tag':'P','negative':1.0,'positive':0.0}]*10),('na_neutral',[{'tag':'N','negative':0.0,'positive':0.0}]*10)]:
    def query(q,indexes,filters,top_k=5,**kw):
        return rows[:top_k] if indexes==['CHUNKS'] else []
    f=function('analyze_divergence',query)
    out['divergence_counterexamples'][label]=json.loads(f(ticker='SYNTHETIC',quarter='Q1',fy='FY27'))
(R/'static_probe_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
