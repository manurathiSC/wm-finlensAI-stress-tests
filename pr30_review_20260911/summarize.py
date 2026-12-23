import csv
import json
from probe import OUT, save

def result(name):
    path=OUT/(name+'.json')
    if not path.exists():return {}
    data=json.loads(path.read_text(encoding='utf-8'))
    return data.get('result',{})

def main():
    selection=result('unused') or json.loads((OUT/'new_selection.json').read_text())
    rows=[]
    for ticker in selection['tickers']:
        c1=result(f'coverage_{ticker}_concall')
        c4=result(f'coverage_{ticker}_concall_Q4')
        p1=result(f'coverage_{ticker}_ppt')
        p4=result(f'coverage_{ticker}_ppt_Q4')
        w=result(f'coverage_{ticker}_wtt_corrected')
        row={'ticker':ticker,'q1_publication':c1.get('broadcast_date'),'q1_summary':bool(c1.get('summary')),'q4_publication':c4.get('broadcast_date'),'q4_summary':bool(c4.get('summary')),'q1_ppt':bool(p1.get('presentation')),'q4_ppt':bool(p4.get('presentation')),'q4_ppt_name':p4.get('presentation',{}).get('pdf_name'),'q1_raw_wtt':len((c1.get('wtt') or {}).get('assessments',[])),'q4_raw_wtt':len((c4.get('wtt') or {}).get('assessments',[])),'fy26_wtt_sample':w.get('total',0),'wtt_sample_dates':';'.join(str(r.get('broadcast_date')) for r in w.get('results',[]))}
        rows.append(row)
    save('coverage_summary',rows)
    with (OUT/'coverage_summary.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    print(json.dumps(rows,indent=2))
    funds=result('batch_get_fundamentals')
    poly=next((r for r in funds if r['ticker']=='POLYCAB'),{})
    presentation=result('coverage_POLYCAB_ppt_Q4').get('presentation',{})
    print('POLYCAB financial units evidence', {k:v for k,v in poly.items() if 'revenue' in k})
    print('POLYCAB page4',json.dumps(presentation.get('page 4'),indent=2))
    probes=['pg_client_schema','pg_quant_client_schema','pg_market_client_schema','pg_mf_client_schema']
    allchecks=[(t,e) for p in probes for t,e in result(p).items()]
    print('SQL schema',len(allchecks),'table-selects',len(set(t for t,e in allchecks)),'unique',sum(not e for t,e in allchecks),'OK')

if __name__=='__main__':main()
