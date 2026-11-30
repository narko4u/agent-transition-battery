#!/usr/bin/env python3
"""One cycle of closed RSI over Wright's harness policy.

The loop is closed when four things are outside the candidate's control:
  1. the slice of tasks it is scored on, fixed before the run and hashed
  2. the incumbent's results, cached from a prior run and reused
  3. the decision rule, stored in the protocol file, not in the prompt
  4. the ledger, append only

What a cycle does:
  - loads the incumbent policy and one candidate policy
  - runs each arm on the same slice (cached if that policy already ran it)
  - builds the paired table and an exact McNemar test
  - promotes, rejects or aborts per the stored rule
  - writes an archive entry with parent lineage either way
  - appends one line to the ledger

This measures the harness, not the weights. A promotion here is provisional until it is confirmed on a
fresh band, and the archive keeps enough to re-run it.

Usage:
  rsi_cycle.py --candidate '{"name":"rounds3","samples":3,"rounds":3}'
  rsi_cycle.py --candidate-file runs/rsi/candidate.json --dry-run
"""
import argparse
import hashlib
import json
import math
import random
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PY = sys.executable
STATE = REPO / 'runs' / 'rsi'


def sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:16]


def policy_key(p):
    keys = ('samples', 'rounds', 'memory', 'prior', 'max_new', 'model')
    return sha({k: p.get(k) for k in keys})


def run_arm(policy, slice_args, out_path, dry=False):
    """Run one arm through local_harness and return {task_id: ok}."""
    if dry:
        rnd = random.Random(policy_key(policy))
        ids = slice_args['ids']
        results = {t: rnd.random() < policy.get('dry_acc', 0.2) for t in ids}
        return results, {'minutes': 0.0, 'wall': 0.0, 'passed': sum(results.values()),
                         'n': len(results)}
    cmd = [PY, '-u', str(REPO / 'tools' / 'local_harness.py'),
           '--family', slice_args['family'],
           '--start', str(slice_args['start']),
           '--limit', str(slice_args['limit']),
           '--samples', str(policy.get('samples', 3)),
           '--rounds', str(policy.get('rounds', 2)),
           '--max-seconds-per-task', str(policy.get('max_seconds_per_task', 600)),
           '--out', str(out_path)]
    if not policy.get('memory', False):
        cmd.append('--no-memory')
    if policy.get('prior', False):
        cmd.append('--prior')
    if policy.get('model'):
        cmd += ['--model', policy['model']]
    t0 = time.time()
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit('harness failed: %s\n%s' % (proc.returncode, proc.stderr[-2000:]))
    res = json.loads(Path(out_path).read_text())
    results = {k: bool(v.get('ok')) for k, v in res['results'].items()}
    meta = {'minutes': res.get('minutes'), 'wall': round(time.time() - t0, 1),
            'passed': res.get('passed'), 'n': res.get('n')}
    return results, meta


def mcnemar(b, c):
    """Exact two-sided McNemar on discordant counts b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def compare(inc, cand, ids):
    b = sum(1 for t in ids if inc.get(t) and not cand.get(t))
    c = sum(1 for t in ids if not inc.get(t) and cand.get(t))
    n = len(ids)
    i_ok = sum(1 for t in ids if inc.get(t))
    c_ok = sum(1 for t in ids if cand.get(t))
    delta = (c_ok - i_ok) / n * 100 if n else 0.0
    return {'n': n, 'incumbent_solved': i_ok, 'candidate_solved': c_ok,
            'delta_points': round(delta, 2), 'gained': c, 'lost': b,
            'discordant': b + c, 'p_exact': round(mcnemar(b, c), 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--family', default='families/bank-hard')
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--limit', type=int, default=40)
    ap.add_argument('--candidate', default=None, help='JSON policy for the challenger')
    ap.add_argument('--candidate-file', default=None)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()

    STATE.mkdir(parents=True, exist_ok=True)
    strategy_path = STATE / 'strategies.json'
    if strategy_path.exists():
        strategies = json.loads(strategy_path.read_text())
    else:
        strategies = {'incumbent': {'name': 'incumbent', 'samples': 3, 'rounds': 2, 'memory': False},
                      'history': []}
        strategy_path.write_text(json.dumps(strategies, indent=1))

    if a.candidate_file:
        cand = json.loads(Path(a.candidate_file).read_text())
    elif a.candidate:
        cand = json.loads(a.candidate)
    else:
        raise SystemExit('give --candidate or --candidate-file')

    inc = strategies['incumbent']
    slice_def = {'family': a.family, 'start': a.start, 'limit': a.limit}
    slice_hash = sha(slice_def)

    if a.dry_run:
        ids = ['dry_%03d' % i for i in range(a.limit)]
        cand.setdefault('dry_acc', 0.3)
        inc.setdefault('dry_acc', 0.2)
    else:
        fam = REPO / a.family / 'family.json'
        famdata = json.loads(fam.read_text())
        names = famdata.get('items') or famdata.get('tasks') or list(famdata)
        if isinstance(names[0], dict):
            names = [n.get('id') or n.get('name') for n in names]
        ids = names[a.start:a.start + a.limit]
    slice_def['ids'] = ids
    slice_hash = sha({'family': a.family, 'start': a.start, 'limit': a.limit, 'ids': ids})

    cache = STATE / 'cache'
    cache.mkdir(exist_ok=True)

    def arm(policy):
        key = policy_key(policy)
        p = cache / ('%s.json' % key)
        if p.exists():
            d = json.loads(p.read_text())
            if d.get('slice') == slice_hash:
                return d['results'], d.get('meta', {})
        out = cache / ('%s.run.json' % key)
        res, meta = run_arm(policy, {'family': a.family, 'start': a.start, 'limit': a.limit, 'ids': ids},
                            out, dry=a.dry_run)
        p.write_text(json.dumps({'slice': slice_hash, 'policy': policy, 'results': res,
                                 'meta': meta}, indent=1))
        return res, meta

    inc_res, inc_meta = arm(inc)
    cand_res, cand_meta = arm(cand)
    stats = compare(inc_res, cand_res, ids)

    rule = json.loads((REPO / 'runs' / 'rsi' / 'rule.json').read_text()) if (STATE / 'rule.json').exists() \
        else {'min_gain_points': 5.0, 'max_p_exact': 0.05}
    promoted = stats['delta_points'] >= rule['min_gain_points'] and stats['p_exact'] <= rule['max_p_exact']

    # SRT-lite: a promotion must not break anything the incumbent already solved in the contract set.
    contract_path = STATE / 'contract.json'
    contract_note = None
    if promoted and contract_path.exists():
        contract = json.loads(contract_path.read_text()).get('items', [])
        broken = [t for t in contract if inc_res.get(t) and not cand_res.get(t)]
        if broken:
            promoted = False
            contract_note = {'broke': len(broken), 'items': broken[:10]}
            stats['contract'] = contract_note

    # Resolution check: with fewer than six discordant pairs, no one-sided result can reach p 0.05.
    if stats['discordant'] < 6 and promoted:
        promoted = False
        contract_note = {'reason': 'underpowered', 'discordant': stats['discordant']}
        stats['contract'] = contract_note

    stamp = time.strftime('%Y%m%dT%H%M%S')
    entry = {'ts': stamp, 'family': a.family, 'slice_hash': slice_hash, 'n': stats['n'],
             'incumbent': inc, 'incumbent_key': policy_key(inc),
             'candidate': cand, 'candidate_key': policy_key(cand),
             'stats': stats, 'rule': rule, 'decision': 'promote' if promoted else 'reject',
             'parent': inc.get('name'), 'minutes': {'incumbent': inc_meta.get('minutes'),
                                                    'candidate': cand_meta.get('minutes')}}

    arch = STATE / 'archive' / ('%s-%s' % (stamp, cand.get('name', 'candidate')))
    arch.mkdir(parents=True, exist_ok=True)
    (arch / 'entry.json').write_text(json.dumps(entry, indent=1))
    (arch / 'candidate.json').write_text(json.dumps(cand, indent=1))
    (arch / 'paired.json').write_text(json.dumps(
        {t: {'incumbent': inc_res.get(t), 'candidate': cand_res.get(t)} for t in ids}, indent=1))

    with (STATE / 'ledger.jsonl').open('a') as f:
        f.write(json.dumps(entry) + '\n')

    if promoted:
        strategies['history'].append({'name': inc.get('name'), 'key': policy_key(inc),
                                      'replaced_at': stamp, 'stats': stats})
        strategies['incumbent'] = {**cand, 'promoted_at': stamp, 'parent': inc.get('name')}
        strategy_path.write_text(json.dumps(strategies, indent=1))

    print(json.dumps({'decision': entry['decision'], **stats,
                      'incumbent': inc.get('name'), 'candidate': cand.get('name'),
                      'archive': str(arch)}, indent=1))
    sys.exit(0 if promoted else 3)


if __name__ == '__main__':
    main()
