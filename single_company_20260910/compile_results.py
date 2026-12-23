"""Compile persisted baseline answers, blind judgments and trace statistics."""
import csv
import hashlib
import json
import statistics
from collections import Counter, defaultdict
from pathlib import Path

R=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text(encoding='utf-8'))
questions=read(R/'questions.json')
case_ids={q['case_id'] for q in questions}
answers={p.stem:read(p) for p in (R/'answers').glob('*.json')}
judgments={p.stem:read(p) for p in (R/'judgments').glob('*.json') if p.stem in case_ids}
def errors(v):
    if isinstance(v,dict):
        out=[str(v[k]) for k in ['error','errors'] if v.get(k)]
        for k,x in v.items():
            if k not in ['error','errors']:out+=errors(x)
        return out
    if isinstance(v,list):return [e for x in v for e in errors(x)]
    return []

call_rows=[]
for c in sorted(case_ids):
    for p in sorted((R/'calls'/c).glob('*.json')):
        d=read(p);es=errors(d.get('result'));message=' | '.join(es)
        if isinstance(d.get('result'),str) and d['result'].lstrip().startswith('Error executing tool'):
            message=d['result']
        if d.get('exit_code',0) and not message:message='Nonzero exit: '+str(d['exit_code'])+' '+d.get('stderr','')[:500]
        if 'timed out' in message.lower() or 'timeout' in message.lower():kind='timeout'
        elif 'NoSuchBucket' in message:kind='missing_s3_bucket'
        elif 'UndefinedTable' in message:kind='missing_sql_table'
        elif 'UndefinedColumn' in message:kind='missing_sql_column'
        elif message:kind='other_error'
        else:kind='no_explicit_error'
        call_rows.append(dict(case_id=c,tool=d['tool'],started_at=d.get('started_at'),elapsed_seconds=d.get('elapsed_seconds'),error_kind=kind,error=message,arguments=json.dumps(d.get('arguments',{}),ensure_ascii=False),trace=str(p.relative_to(R))))

def csv_write(name,rows):
    if not rows:return
    with (R/name).open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
csv_write('tool_calls.csv',call_rows)
score_rows=[]
for q in questions:
    c=q['case_id'];a=answers.get(c,{});j=judgments.get(c,{})
    cc=[x for x in call_rows if x['case_id']==c]
    score_rows.append(dict(case_id=c,ticker=q['ticker'],category=q['category'],skills=';'.join(a.get('selected_skills',[])),answer_status=a.get('status','pending'),task_resolution=j.get('task_resolution','pending'),score=j.get('overall_score',''),calls=len(cc),timeouts=sum(x['error_kind']=='timeout' for x in cc),explicit_errors=sum(x['error_kind']!='no_explicit_error' for x in cc),summed_call_seconds=round(sum(x['elapsed_seconds'] or 0 for x in cc),2),critical_flags=json.dumps(j.get('critical_flags',[])),answer='answers/'+c+'.json',judgment='judgments/'+c+'.json'))
csv_write('scorecard.csv',score_rows)

tool_stats=[]
for t in sorted({x['tool'] for x in call_rows}):
    rows=[x for x in call_rows if x['tool']==t];ts=[x['elapsed_seconds'] for x in rows if x['elapsed_seconds'] is not None]
    tool_stats.append(dict(tool=t,calls=len(rows),explicit_errors=sum(x['error_kind']!='no_explicit_error' for x in rows),timeouts=sum(x['error_kind']=='timeout' for x in rows),median_seconds=round(statistics.median(ts),2),max_seconds=max(ts)))
csv_write('tool_summary.csv',tool_stats)

summary=dict(planned_cases=len(questions),saved_answers=len(answers),judged_cases=len(judgments),task_resolution=dict(Counter(j.get('task_resolution','pending') for j in judgments.values())),mean_quality_score=round(statistics.mean(j['overall_score'] for j in judgments.values()),2) if judgments else None,critical_flag_cases=sum(bool(j.get('critical_flags')) for j in judgments.values()),baseline_calls=len(call_rows),error_kinds=dict(Counter(x['error_kind'] for x in call_rows)),category_results={})
for category in sorted({q['category'] for q in questions}):
    rows=[x for x in score_rows if x['category']==category]
    summary['category_results'][category]=dict(cases=len(rows),outcomes=dict(Counter(x['task_resolution'] for x in rows)),mean_quality=round(statistics.mean(x['score'] for x in rows if isinstance(x['score'],(int,float))),2) if any(isinstance(x['score'],(int,float)) for x in rows) else None)
(R/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
parts=['# Single-company analyst stress test: answers\n\nBaseline agent simulations; answers retained as judged, including limitations and errors.\n']
for q in questions:
    c=q['case_id'];a=answers.get(c);j=judgments.get(c,{})
    parts+=['\n---\n\n## '+c+'\n\n'+q['question']+'\n']
    if a:parts+=['\n'+a['answer_markdown']+'\n\nIndependent judgment: **'+j.get('task_resolution','pending')+'**; quality score '+str(j.get('overall_score','pending'))+'/100. [Full judgment](judgments/'+c+'.json).\n']
    else:parts+=['\nPending.\n']
(R/'all_answers.md').write_text(''.join(parts),encoding='utf-8')
issues=[]
for c,j in judgments.items():
    for text in j.get('recommended_improvements',[]):
        issues.append(dict(case_id=c,outcome=j.get('task_resolution'),recommendation=text,judgment='judgments/'+c+'.json'))
csv_write('judge_improvements.csv',issues)
print(json.dumps(summary,indent=2))
