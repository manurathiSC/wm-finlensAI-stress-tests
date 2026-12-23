"""Make timeline retrieval period-specific and preserve per-source failures."""
import ast
from pathlib import Path

root=Path(__file__).resolve().parents[4]
path=root/'backend/app/mcp_server/server.py'
text=path.read_text(encoding='utf-8')
node=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='track_over_time')
lines=text.splitlines(keepends=True)
body=''.join(lines[node.lineno-1:node.end_lineno])
body=body.replace('''    runs = list_s3_runs(ticker=ticker)''','''    if quarters_back < 1 or top_k < 1 or set(sources) - {"concall", "wtt", "ppt", "news", "broker"}:
        return json.dumps({"error": "Use positive limits and supported sources.", "status": "invalid_request"})
    runs = list_s3_runs(ticker=ticker)''')
body=body.replace('''        entry: dict = {}''','''        entry: dict = {}
        errors: dict = {}''')
body=body.replace('''                    for item in concall:
                        tn = item.get("theme_name", "")
                        if tn:
                            theme_quarter_hits[tn] = theme_quarter_hits.get(tn, 0) + 1''','''                    for tn in {item.get("theme_name") for item in concall if item.get("theme_name")}:
                        theme_quarter_hits[tn] = theme_quarter_hits.get(tn, 0) + 1''')
body=body.replace('wtt_base = _build_filters(ticker=ticker)', 'wtt_base = q_base')
body=body.replace('''                news_base = _build_filters(ticker=ticker)
                news = query_indexes(query, [S3_VECTOR_INDEX_NEWS], news_base, top_k,
                                     bucket_name=S3_VECTOR_BUCKET_NEWS)''','''                lower, upper = comparison_window(run["quarter"], run["fy"], coverage_days=0)
                news_base = _build_filters(ticker=ticker)
                news_base["date_ts"] = {
                    "$gte": int(datetime.fromisoformat(lower).replace(tzinfo=timezone.utc).timestamp()),
                    "$lte": int(datetime.fromisoformat(upper).replace(tzinfo=timezone.utc).timestamp()) + 86399,
                }
                news = query_indexes(query, [S3_VECTOR_INDEX_NEWS], news_base, top_k,
                                     bucket_name=S3_VECTOR_BUCKET_NEWS)
                news = [item for item in news if iso_date(item.get("date")) and lower <= iso_date(item["date"]) <= upper]''')
for source in ['concall','wtt','ppt','news','broker']:
    body=body.replace('''            except Exception:
                pass''',f'''            except Exception as exc:
                errors["{source}"] = str(exc)''',1)
body=body.replace('''        by_quarter[q_label] = entry''','''        if errors:
            entry["errors"] = errors
        by_quarter[q_label] = entry''')
body=body.replace('''        "trajectory": trajectory,''','''        "trajectory": "not_assessed",
        "retrieval_pattern": trajectory,
        "trajectory_basis": "Semantic retrieval presence is not proof of business escalation or resolution; assess the dated evidence.",''')
text=''.join(lines[:node.lineno-1])+body+'\n'+''.join(lines[node.end_lineno:])
ast.parse(text)
path.write_text(text,encoding='utf-8')

qpath=root/'backend/app/mcp_server/pg_quant_client.py'
q=qpath.read_text(encoding='utf-8')
q=q.replace('rebal_date is accepted for signature compatibility and ignored: each table is', 'Historical rebal_date requests are rejected; each table is')
q=q.replace('rebal_date is accepted for signature compatibility and ignored; every table', 'Historical rebal_date requests are rejected; every table')
q=q.replace('rebal_date is accepted for signature compatibility and ignored.', 'Historical rebal_date requests are rejected rather than silently using latest data.')
qpath.write_text(q,encoding='utf-8')

for name in ['adaptive-sector-report','sector-report']:
    p=root/'backend/app/mcp_server/skills'/f'{name}.md'
    t=p.read_text(encoding='utf-8')
    for old,new in {
        'high P_ratio, low delivery_rate':'high planned-action share plus documented missed milestones',
        'WTT E_ratio + news sentiment + delivery_rate':'dated commitment outcomes, quantitative operating evidence and news sentiment',
        'delivery_rate +':'documented commitment outcomes +',
        'low delivery_rate':'documented missed commitments',
        'delivery_rate gap':'documented promise-versus-outcome gap',
        'WTT delivery rate vs guided timelines':'WTT commitment evidence versus guided timelines',
        '[delivery_rate or "No WTT data"]':'[documented outcomes or unavailable evidence; no population rate]',
    }.items():t=t.replace(old,new)
    p.write_text(t,encoding='utf-8')
p=root/'backend/app/mcp_server/skills/peer-comparison.md'
t=p.read_text(encoding='utf-8').replace('- Quantify everything: delivery_rate, E_ratio, avg_positive — not qualitative labels only', '- Quantify available evidence and action/sentiment measures; population delivery_rate remains unavailable.')
p.write_text(t,encoding='utf-8')
print('Updated timeline periods, errors, and remaining rate-based instructions.')
