"""Summarize recorded experiments; never equate a successful process with a good answer."""
import json
from pathlib import Path
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
rows = []
for group in ('runs_live', 'runs_healthy', 'runs_healthy_repeat'):
    for dest in sorted((BASE / group).glob('*/*')):
        calls = []
        trace = dest / 'tools.jsonl'
        if trace.exists():
            for line in trace.read_text(encoding='utf-8').splitlines():
                try:
                    calls.append(json.loads(line))
                except ValueError:
                    pass  # An active process may still be writing its last line.
        record_path = dest / 'result.json'
        record = json.loads(record_path.read_text()) if record_path.exists() else {}
        client_calls = {}
        events_path = dest / 'events.jsonl'
        if events_path.exists():
            for line in events_path.read_text(encoding='utf-8').splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                item = event.get('item', {})
                if item.get('type') == 'mcp_tool_call':
                    client_calls[item['id']] = item
        broker = [c for c in calls if c['name'] == 'get_broker_data' or
                  (c['name'] == 'get_source_data' and c['arguments'].get('source') == 'broker')]
        auth = [c['name'] for c in calls if 'invalid_api_key' in json.dumps(c) or
                'Incorrect API key' in json.dumps(c)]
        prefix = {'runs_healthy': 'healthy_', 'runs_healthy_repeat': 'healthy_repeat_'}.get(group, '')
        judgment_path = BASE / 'judgments' / f'{prefix}{dest.parent.name}_{dest.name}.json'
        judgment = json.loads(judgment_path.read_text(encoding='utf-8')) if judgment_path.exists() else {}
        rows.append({
            'group': group, 'arm': dest.parent.name, 'case': dest.name,
            'completed': bool(record), 'process_exit': record.get('process_exit'),
            'answer_present': (dest / 'answer.md').exists(),
            'calls': len(calls),
            'client_tool_attempts': len(client_calls),
            'client_failed_calls': [{'tool': c.get('tool'), 'timeout': 'timed out' in str(c.get('error', ''))}
                                    for c in client_calls.values() if c.get('status') == 'failed'],
            'data_calls': sum(c['name'] not in ('health_check', 'discover_data', 'get_skill_playbook') for c in calls),
            'skills': [c['arguments'].get('skill_name') for c in calls if c['name'] == 'get_skill_playbook'],
            'broker_attempted': bool(broker),
            'source_calls': sum(c['name'] in ('get_source_data', 'get_raw_document') for c in calls),
            'authentication_failure_calls': auth,
            'elapsed_seconds': record.get('elapsed_seconds'),
            'resolution': judgment.get('task_resolution', 'not_yet_independently_judged'),
            'critical_failure': judgment.get('critical_failure'),
            'judgment': str(judgment_path.relative_to(BASE)) if judgment else None,
        })
payload = {'generated_at': datetime.now(timezone.utc).isoformat(), 'runs': rows,
           'limitations': ['Process completion is not answer resolution.',
                          'No observed authentication error is not proof of every dependency being healthy.',
                          'The earlier 120-question bank is a separate, unexecuted benchmark.']}
(BASE / 'run_audit.json').write_text(json.dumps(payload, indent=2), encoding='utf-8')
for r in rows:
    print(r['group'], r['arm'], r['case'], 'done' if r['completed'] else 'running',
          'calls', r['calls'], 'auth_errors', len(r['authentication_failure_calls']), r['resolution'])
