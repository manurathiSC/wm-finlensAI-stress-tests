"""Persist manually synthesized answers and deterministic execution metadata."""
import json
from pathlib import Path
RUN=Path(__file__).resolve().parent

def save(case_id,skill,answer,status='partial',notes=None):
    q=next(q for q in json.loads((RUN/'questions.json').read_text(encoding='utf-8')) if q['case_id']==case_id)
    paths=sorted((RUN/'calls'/case_id).glob('*.json'))
    records=[json.loads(p.read_text(encoding='utf-8')) for p in paths]
    def source_fields(value,key):
        found=[]
        if isinstance(value,dict):
            if key in value:found.append(str(value[key]))
            for v in value.values():found+=source_fields(v,key)
        elif isinstance(value,list):
            for v in value:found+=source_fields(v,key)
        return sorted(set(found))
    flow=[]
    for i,d in enumerate(records,1):
        v=d['result'];idx=source_fields(v,'index')+source_fields(v,'indexes');b=source_fields(v,'bucket')+source_fields(v,'buckets')
        if isinstance(v,list):count=str(len(v))+' top-level items'
        elif isinstance(v,dict):count=str(v.get('count',v.get('total','not exposed as a single count')))
        else:count='playbook text'
        flow.append(f"{i}. `{d['tool']}` `{json.dumps(d['arguments'],ensure_ascii=False)}` — indexes: {', '.join(idx) or 'not exposed in response'}; buckets: {', '.join(b) or 'not exposed in response'}; returned: {count}; ~{len(d['raw_response'])//4:,} response tokens; {d['elapsed_seconds']:.1f}s.")
    inp=(sum(len(d['raw_response']) for d in records)+len(q['question']))/4
    out=len(answer)/4
    estimate=inp*3/1e6+out*15/1e6
    summary='\n\n---\nSkill: '+skill+'\nWhy: '+q['category'].replace('_',' ')+' intent.\n\nFlow:\n\n'+'\n'.join(flow)+f'\n\nTotal calls: {len(records)}. Response-text input proxy: ~{inp/1000:.1f}k tokens; answer ~{out/1000:.1f}k. Command-rate cost proxy: ~${estimate:.3f} (±50%; $3/M input, $15/M output; excludes repeated conversation context and tool-service charges; not measured billing).'
    d={'case_id':case_id,'question':q['question'],'parse':{'ticker':q['ticker'],'period':'Q1FY27 / recent six-month publication window','as_of':q['as_of'],'depth':'detailed' if q['category'] not in ['latest','exhaustive_news'] else 'targeted','focus':q['category']},'selected_skills':[skill],'answer_markdown':answer+summary,'status':status,'trace_files':[str(p.relative_to(RUN)) for p in paths],'notes':notes or [],'responder':'root agent simulation; original static review visible in context'}
    (RUN/'answers'/(case_id+'.json')).write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Saved',case_id,len(records),'calls')
