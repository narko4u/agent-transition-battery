#!/usr/bin/env python3
"""Hard-band baseline: attempts to solve, not accuracy.

On items the model fails outright, binary accuracy is zero and tells us nothing. What moves is how many
attempts it needs before one succeeds, so this records, per item:

  solved_at   the first sample index that passed, or None
  pass@1      solved on the first sample
  pass@k      solved on any sample

That converts a floor into a slope. Any later route that needs fewer attempts is showing a real gradient,
and the paired test on solve-within-k remains valid because both arms see the same items.

Run:
  python3 tools/hard_baseline.py --family families/bank-hard --samples 3 --cap-usd 0.20
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from lm import Meter  # noqa: E402

SYS = ('You write Python. Return only code in one fenced block, defining exactly the named function. '
       'No prose and no markdown outside the block.')


def extract(text):
    m = re.search(r'```(?:python)?\s*(.*?)```', text, re.S)
    return (m.group(1) if m else text).strip()


def grade(code, test_path, timeout=60):
    if not code.strip():
        return False
    with tempfile.TemporaryDirectory(prefix='hb-') as td:
        p = Path(td)
        (p / 'solution.py').write_text(code)
        t = p / Path(test_path).name
        t.write_text(Path(test_path).read_text())
        try:
            return subprocess.run([sys.executable, str(t)], cwd=td, capture_output=True,
                                  timeout=timeout).returncode == 0
        except subprocess.TimeoutExpired:
            return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--family', default='families/bank-hard')
    ap.add_argument('--samples', type=int, default=3)
    ap.add_argument('--cap-usd', type=float, default=0.20)
    ap.add_argument('--out', default='/home/vault/work/hard-baseline.json')
    a = ap.parse_args()

    fam = ROOT / a.family
    tasks = json.loads((fam / 'family.json').read_text())['tasks']
    meter = Meter(a.cap_usd)
    t0 = time.time()
    rows = {}

    for i, t in enumerate(tasks, 1):
        user = 'Task: %s\n\nDefine exactly the function named %s.' % (t['spec'], t.get('entry'))
        solved_at = None
        for k in range(a.samples):
            if meter.usd >= meter.cap:
                break
            try:
                code = extract(meter.chat(SYS, user, max_tokens=2200, temperature=0.8 if k else 0.0))
            except Exception:
                code = ''
            if grade(code, fam / t['tests']):
                solved_at = k
                break
        rows[t['id']] = {'solved_at': solved_at, 'samples_used': a.samples}
        if i % 20 == 0:
            solved = sum(1 for r in rows.values() if r['solved_at'] is not None)
            print('%d/%d items, solved %d, spend $%.3f, %.1f min'
                  % (i, len(tasks), solved, meter.usd, (time.time() - t0) / 60), flush=True)
        if meter.usd >= meter.cap:
            print('cap reached at item %d' % i, flush=True)
            break

    n = len(rows)
    solved_any = sum(1 for r in rows.values() if r['solved_at'] is not None)
    solved_first = sum(1 for r in rows.values() if r['solved_at'] == 0)
    attempts = [r['solved_at'] + 1 for r in rows.values() if r['solved_at'] is not None]
    res = {
        'kind': 'hard-baseline', 'family': a.family, 'items': n, 'samples': a.samples,
        'pass_at_1': round(solved_first / n, 4) if n else 0.0,
        'pass_at_k': round(solved_any / n, 4) if n else 0.0,
        'mean_attempts_when_solved': round(sum(attempts) / len(attempts), 2) if attempts else None,
        'spend_usd': round(meter.usd, 4), 'minutes': round((time.time() - t0) / 60, 1),
        'results': rows,
    }
    Path(a.out).write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != 'results'}))


if __name__ == '__main__':
    main()
