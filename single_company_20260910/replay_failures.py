"""Post-baseline sequential replay. Run only after answer agents finish calls."""
import json
from pathlib import Path
from runner import call

R=Path(__file__).resolve().parent
chosen=[('PCBL_05','get_stock_prices'),('ACUTAAS_05','get_news_data'),('WELCORP_03','track_over_time'),('WELCORP_05','get_fundamentals'),('FSL_05','get_liquidity_profile'),('PCBL_02','get_raw_document')]
out=[]
health,hp=call('diagnostic_sequential_replay','health_check',{})
for case,tool in chosen:
    files=sorted((R/'calls'/case).glob('*_'+tool+'.json'))
    if not files:
        print('No baseline trace',case,tool,flush=True);continue
    old=json.loads(files[-1].read_text(encoding='utf-8'))
    value,path=call('diagnostic_sequential_replay',tool,old['arguments'])
    new=json.loads(path.read_text(encoding='utf-8'))
    row={'baseline_case':case,'tool':tool,'arguments':old['arguments'],'baseline_trace':str(files[-1].relative_to(R)),'replay_trace':str(path.relative_to(R)),'baseline_elapsed_seconds':old['elapsed_seconds'],'replay_elapsed_seconds':new['elapsed_seconds'],'baseline_result':old['result'],'replay_result':value}
    out.append(row)
    print(case,tool,new['elapsed_seconds'],str(value)[:160],flush=True)
    (R/'sequential_replays.json').write_text(json.dumps({'protocol':'One outstanding root request, after answer cohorts finished; same baseline arguments, no answer rewriting','health_trace':str(hp.relative_to(R)),'replays':out},indent=2,ensure_ascii=False),encoding='utf-8')

# Correct a responder argument error separately from identical-argument replays.
value,path=call('diagnostic_correct_news_mode','get_news_data',dict(ticker='ACUTAAS',date_from='2026-08-01',date_to='2026-09-10',mode='filter',top_k=100))
(R/'correct_news_mode.json').write_text(json.dumps({'reason':'Baseline ACUTAAS_05 used undocumented mode=sql; documented SQL selector is mode=filter. This is a corrected diagnostic, not the original answer.','trace':str(path.relative_to(R)),'result':value},indent=2,ensure_ascii=False),encoding='utf-8')
print('Correct news mode',str(value)[:200],flush=True)
