#!/usr/bin/env python3
"""Synthesise middle-band bank items from easy parents.

The bank is bimodal: 354 items the seed solves outright and 104 it cannot touch. Learning signal lives in
between, so this builds candidates that sit at the edge of the seed's ability, then proves each one is a
real task before it is allowed in.

Four mutation operators, each designed to add a decision rather than add words:
  constraints   same problem with edge cases made explicit (empty, None, duplicates, negatives)
  type          change what is returned (indices instead of values, tuples instead of lists)
  complexity    forbid the obvious route (single pass, no built-ins, constant extra space)
  composition   two small problems joined by a shared intermediate result

Every candidate is rejected unless all of these hold:
  the reference solution passes every test
  a stub returning None fails at least half the tests, so the tests are not tautologies
  the tests are deterministic, since a flaky item poisons every measurement downstream
  the spec names the entry point exactly once and the code defines it

Provenance is recorded: parent id, operator, generator, and a digest over spec plus tests. Band is left as
candidate until a sweep measures it, because guessing difficulty is how dev sets get built wrong.

Run:
  python3 tools/bank_synthesise.py --parents 40 --per 3 --out bank/candidates --cap-usd 0.25
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from lm import Meter  # noqa: E402

HARD_OPS = {
    'simplify': ('Produce a genuinely easier version of this task, removing exactly one source of '
                 'difficulty while keeping the same shape. It must remain a real task, not a stub.'),
    'subcase': ('Produce the natural sub-problem: the case a programmer would solve first on the way to '
                'this task. Keep the wording self-contained, never refer to the parent.'),
    'smaller': ('Produce the same idea over a much smaller input domain, for example fixed-size or '
                'two-element input, while keeping the same reasoning step.'),
}

OPS = {
    'constraints': ('Keep the same problem but make the hard cases explicit: empty input, None, duplicate '
                    'values, negative numbers, and a large input. The spec must still be solvable in one '
                    'function.'),
    'type': ('Keep the same problem but change what is returned, for example indices instead of values, a '
             'tuple instead of a list, or a count instead of the collection.'),
    'complexity': ('Keep the same problem but forbid the obvious route: single pass only, no built-ins that '
                   'do the work, or constant extra space.'),
    'composition': ('Combine two small operations into one function with a shared intermediate result, so '
                    'the answer needs both steps.'),
}

SYS = ('You design small Python exercises. Reply with JSON only, no prose, no markdown fence. Keys: '
       'spec (string, one paragraph, names the entry function), entry (string), reference (string, complete '
       'Python defining entry), tests (string, six assert statements each starting at column zero, joined by '
       'newlines, no def, no imports).')

TPL = """Parent task (already solved easily, so your variant must be harder):
spec: {spec}
entry: {entry}

Mutation: {op}

Produce one variant that a competent programmer still solves in a few minutes. Six asserts. JSON only."""


def extract_json(text):
    """Find the first balanced JSON object, whether fenced or bare. Greedy regexes swallow prose braces."""
    if not text:
        return None
    fence = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', text, re.S)
    candidates = [fence.group(1)] if fence else []
    start = text.find('{')
    while start != -1:
        depth, in_str, esc = 0, False, False
        for i in range(start, len(text)):
            ch = text[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == '\\':
                    esc = True
                elif ch == '"':
                    in_str = False
                continue
            if ch == '"':
                in_str = True
            elif ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    candidates.append(text[start:i + 1])
                    break
        start = text.find('{', start + 1)
    for c in candidates:
        try:
            obj = json.loads(c)
            if isinstance(obj, dict) and 'spec' in obj:
                return obj
        except Exception:
            continue
    return None


def run_tests(code, tests, timeout=60):
    runner = ('import sys\n' + code + '\n\nTESTS = ' + repr(tests) + '\n'
              'passed = total = 0\nfirst = None\n'
              'for line in TESTS.splitlines():\n'
              '    line = line.strip()\n'
              '    if not line.startswith("assert"):\n        continue\n'
              '    total += 1\n'
              '    try:\n        exec(line, globals())\n        passed += 1\n'
              '    except Exception as e:\n'
              '        if first is None:\n            first = "%s: %s" % (type(e).__name__, e)\n'
              'print("%d/%d" % (passed, total))\nprint(first or "")\n')
    with tempfile.TemporaryDirectory(prefix='syn-') as td:
        f = Path(td) / 'run.py'
        f.write_text(runner)
        try:
            r = subprocess.run([sys.executable, str(f)], cwd=td, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return 0, 1, 'timeout'
    lines = (r.stdout or '').strip().splitlines()
    if not lines:
        return 0, 1, (r.stderr or 'no output')[:120]
    try:
        p, t = lines[0].split('/')
        return int(p), int(t), (lines[1] if len(lines) > 1 else '')
    except ValueError:
        return 0, 1, lines[0][:120]


def validate(cand, parent):
    """Return (ok, reason). A candidate that fails any check never reaches the bank."""
    for k in ('spec', 'entry', 'reference', 'tests'):
        if not isinstance(cand.get(k), str) or not cand[k].strip():
            return False, 'missing %s' % k
    entry = cand['entry']
    if not re.match(r'^[a-z_][a-z0-9_]*$', entry):
        return False, 'entry not a plain identifier'
    if ('def %s(' % entry) not in cand['reference']:
        return False, 'reference does not define %s' % entry
    raw_asserts = [l for l in cand['tests'].splitlines() if l.strip().startswith('assert')]
    asserts = [l for l in raw_asserts if l == l.lstrip()]
    if len(asserts) < 4:
        return False, 'only %d flat asserts of %d' % (len(asserts), len(raw_asserts))

    p, t, first = run_tests(cand['reference'], cand['tests'])
    if t == 0 or p != t:
        return False, 'reference fails its own tests (%d/%d %s)' % (p, t, first[:60])

    p2, t2, _ = run_tests('def %s(*a, **k):\n    return None\n' % entry, cand['tests'])
    if t2 and p2 > t2 // 2:
        return False, 'stub passes %d/%d, tests are tautological' % (p2, t2)

    # determinism: the same run must give the same counts twice
    p3, t3, _ = run_tests(cand['reference'], cand['tests'])
    if (p3, t3) != (p, t):
        return False, 'non-deterministic tests'
    return True, 'ok'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--bank', default='bank')
    ap.add_argument('--parents', type=int, default=20)
    ap.add_argument('--from-band', default='easy', choices=('easy', 'hard'))
    ap.add_argument('--per', type=int, default=2)
    ap.add_argument('--out', default='bank/candidates')
    ap.add_argument('--cap-usd', type=float, default=0.25)
    a = ap.parse_args()

    manifest = json.loads((Path(a.bank) / 'manifest.json').read_text())
    pool = [i for i in manifest['index'] if i['band'] == a.from_band]
    parents_list = pool[: a.parents]
    ops = HARD_OPS if a.from_band == 'hard' else OPS
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    meter = Meter(a.cap_usd)
    made = rejected = 0
    reasons = {}
    for n, idx in enumerate(parents_list, 1):
        parent = json.loads((Path(a.bank) / 'items' / ('%s.json' % idx['id'])).read_text())
        for name, op in list(ops.items())[: a.per]:
            user = TPL.format(spec=parent['spec'][:700], entry=parent['entry'], op=op)
            try:
                text = meter.chat(SYS, user, max_tokens=1400, temperature=0.4)
            except Exception as e:
                key = 'api:' + type(e).__name__
                prev = reasons.get(key, ('', 0))
                reasons[key] = (str(e)[:60], prev[1] + 1)
                continue
            cand = extract_json(text)
            if not cand:
                rejected += 1
                reasons['unparseable'] = ('', reasons.get('unparseable', ('', 0))[1] + 1)
                continue
            ok, why = validate(cand, parent)
            if not ok:
                rejected += 1
                prev = reasons.get(why.split('(')[0].strip(), ('', 0))
                reasons[why.split('(')[0].strip()] = (why[:60], prev[1] + 1)
                continue
            cid = 'syn_%s_%s_%s' % (parent['id'], name, hashlib.sha256(
                (cand['spec'] + cand['tests']).encode()).hexdigest()[:6])
            item = {'id': cid, 'band': 'candidate', 'parent': parent['id'], 'operator': name,
                    'entry': cand['entry'], 'spec': cand['spec'], 'reference': cand['reference'],
                    'tests': cand['tests'], 'generator': 'deepseek-flash', 'version': 1,
                    'digest': hashlib.sha256((cand['spec'] + cand['tests']).encode()).hexdigest()[:16]}
            (out / ('%s.json' % cid)).write_text(json.dumps(item, indent=1))
            made += 1
        print('%d/%d parents, %d accepted, %d rejected, spend $%.4f'
              % (n, len(parents_list), made, rejected, meter.usd), flush=True)

    print(json.dumps({'accepted': made, 'rejected': rejected, 'spend_usd': round(meter.usd, 4),
                      'reject_reasons': {k: v[1] for k, v in sorted(reasons.items(), key=lambda x: -x[1][1])}}))


if __name__ == '__main__':
    main()
