#!/usr/bin/env python3
"""Materialise bank items into a scored family, so unbanded items can be measured the same way as the rest.

Why a family and not a bank-only path: the seed scorer already speaks families, and adding a second scoring
path would mean two instruments to keep in step. One path, one number.

Run:
  python3 tools/bank_to_family.py --band unbanded --out families/bank-unbanded
"""
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bank', default='bank')
    ap.add_argument('--band', default='unbanded')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    manifest = json.loads((Path(a.bank) / 'manifest.json').read_text())
    want = [i for i in manifest['index'] if i['band'] == a.band]
    if a.limit:
        want = want[: a.limit]

    dest = ROOT / a.out
    tests_dir = dest / 'tests'
    if tests_dir.exists():
        shutil.rmtree(tests_dir)
    tests_dir.mkdir(parents=True, exist_ok=True)

    tasks = []
    for i in want:
        item = json.loads((Path(a.bank) / 'items' / ('%s.json' % i['id'])).read_text())
        tname = 'test_%s.py' % item['id']
        # the battery imports the candidate solution into the test module; synthesised tests are flat
        # asserts with no imports of their own, so the same preamble has to be supplied here
        header = ('import os\nimport sys\n\n'
                  'sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n'
                  'from solution import *  # noqa: F401,F403\n\n')
        (tests_dir / tname).write_text(header + item['tests'] + '\n')
        tasks.append({'id': item['id'], 'entry': item['entry'], 'spec': item['spec'],
                      'tests': 'tests/' + tname, 'timeout_s': 60})

    (dest / 'family.json').write_text(json.dumps({'name': a.band, 'tasks': tasks}, indent=1))
    print('wrote %d tasks to %s' % (len(tasks), dest))


if __name__ == '__main__':
    main()
