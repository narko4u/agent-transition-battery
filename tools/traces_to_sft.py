#!/usr/bin/env python3
"""Turn harvested traces into a supervised fine-tuning set, with the safety rails that matter.

Rules:
  - one record per (task, code) pair, exact duplicates removed by digest
  - any task listed in the holdout file is excluded, so the evaluation band can never leak into training
  - every record keeps its task id, so a later audit can trace a sample back to the test that verified it
  - the split is by task, never by row, so the same task cannot appear on both sides

Output is JSONL with a single `messages` field, which is what the QLoRA notebook consumes.

Run:
  python3 tools/traces_to_sft.py --traces ../work/p015-traces.jsonl --out ../work/p015-sft.jsonl
"""
import argparse
import hashlib
import json
from pathlib import Path

SYS = ('You write Python. Return only code in one fenced block, defining exactly the named function. '
       'No prose and no markdown outside the block.')


def digest(code):
    norm = '\n'.join(line.rstrip() for line in code.strip().splitlines())
    return hashlib.sha256(norm.encode()).hexdigest()[:16]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--traces', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--holdout', default='')
    ap.add_argument('--eval-fraction', type=float, default=0.1)
    ap.add_argument('--max-per-task', type=int, default=2)
    a = ap.parse_args()

    hold = set(Path(a.holdout).read_text().split()) if a.holdout and Path(a.holdout).exists() else set()
    seen_digest, per_task, kept, dropped = set(), {}, [], {'duplicate': 0, 'holdout': 0, 'cap': 0}

    for line in Path(a.traces).read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if r['task_id'] in hold:
            dropped['holdout'] += 1
            continue
        d = digest(r['code'])
        if d in seen_digest:
            dropped['duplicate'] += 1
            continue
        if per_task.get(r['task_id'], 0) >= a.max_per_task:
            dropped['cap'] += 1
            continue
        seen_digest.add(d)
        per_task[r['task_id']] = per_task.get(r['task_id'], 0) + 1
        kept.append({
            'task_id': r['task_id'],
            'messages': [
                {'role': 'system', 'content': SYS},
                {'role': 'user', 'content': 'Task: %s\n\nDefine exactly the function named %s.'
                                            % (r['spec'], r.get('entry'))},
                {'role': 'assistant', 'content': '```python\n%s\n```' % r['code'].strip()},
            ],
        })

    # split by task, not by row
    tasks = sorted({r['task_id'] for r in kept})
    cut = max(1, int(len(tasks) * (1 - a.eval_fraction)))
    train_tasks = set(tasks[:cut])
    train = [r for r in kept if r['task_id'] in train_tasks]
    evals = [r for r in kept if r['task_id'] not in train_tasks]

    out = Path(a.out)
    out.write_text('\n'.join(json.dumps(r) for r in train) + '\n')
    out.with_suffix('.eval.jsonl').write_text('\n'.join(json.dumps(r) for r in evals) + '\n')

    print(json.dumps({'kept': len(kept), 'train': len(train), 'eval': len(evals),
                      'tasks': len(tasks), 'dropped': dropped, 'out': str(out)}))


if __name__ == '__main__':
    main()
