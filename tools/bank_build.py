#!/usr/bin/env python3
"""Build the evaluation bank item layer with provenance and digests.

What it does, in order:
  1. reads every family we hold, taking only items with a spec, an entry point and a test file
  2. dedupes by a digest of the spec text plus the test source, so the same task cannot enter twice under
     two ids, which is the error that made P-004 meaningless
  3. assigns a difficulty band from measured seed outcomes where we have them, and marks the rest unbanded
     rather than guessing
  4. writes one file per item plus an index that carries its digest, so a later edit to a test is detectable
  5. refuses to overwrite an existing bank unless --force, because a bank that changes silently is worse
     than no bank

Custody note: this writes into the repo so the build is reviewable. Moving it to a root-owned path is a
separate approved step, handled by tools/bank_install.sh, because that needs sudo and Eddie's approval.

Run:
  python3 tools/bank_build.py --out bank
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SOURCES = (
    'families/python-basics',
    'families/mbpp-basics',
    'families/mbpp-devpool',
    'families/mbpp-sub120',
    'families/text-basics',
    'families/list-basics',
)

BAND_EASY = 0.85
BAND_HARD = 0.35


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


def attempts_bands():
    """Bands from attempts-to-solve on the same harness that will measure progress.

    A single-shot scorer produced our earlier labels and disagreed with a three-sample run on 15 of 100
    hard items, so difficulty is harness-relative. The harness that measures is the harness that bands.
    """
    out = {}
    p = Path('/home/vault/work/hard-baseline.json')
    if not p.exists():
        return out
    data = json.loads(p.read_text())
    for item_id, rec in (data.get('results') or {}).items():
        at = rec.get('solved_at')
        if at == 0:
            out[item_id] = 'easy'
        elif at is None:
            out[item_id] = 'hard'
        else:
            out[item_id] = 'middle'
    return out


def band_for(score):
    if score is None:
        return 'unbanded'
    if score >= BAND_EASY:
        return 'easy'
    if score <= BAND_HARD:
        return 'hard'
    return 'middle'


def seed_scores():
    """Measured seed outcomes per item, from the devpool sweep."""
    out = {}
    for path in ('/home/vault/work/seed-scores-devpool.json',
                 '/home/vault/work/bank-unbanded-scores.json',
                 '/home/vault/work/bank-candidates-scores.json',
                 '/home/vault/work/bank-candhard-scores.json'):
        p = Path(path)
        if not p.exists():
            continue
        data = json.loads(p.read_text())
        for item_id, rec in (data.get('results') or {}).items():
            if isinstance(rec, dict):
                # dense score where the sweep recorded one, because a binary pass hides partial credit
                out[item_id] = float(rec.get('score', 1.0 if rec.get('pass') else 0.0))
    for name in ('p004r-hold60.json', 'p003-hold60.json', 'local-4b-hold60.json'):
        q = ROOT / 'runs' / name
        if not q.exists():
            continue
        d = json.loads(q.read_text())
        for item_id, rec in (d.get('results') or {}).items():
            if isinstance(rec, dict) and 'pass' in rec:
                out.setdefault(item_id, 1.0 if rec['pass'] else 0.0)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='bank')
    ap.add_argument('--force', action='store_true')
    a = ap.parse_args()

    out = ROOT / a.out
    if out.exists() and not a.force:
        raise SystemExit('%s exists; pass --force to rebuild (this replaces the bank)' % out)

    scores = seed_scores()
    bands_override = attempts_bands()
    items_dir = out / 'items'
    if items_dir.exists():
        shutil.rmtree(items_dir)
    items_dir.mkdir(parents=True, exist_ok=True)

    seen = {}
    index = []
    duplicate_of = []
    for src in SOURCES:
        fam = ROOT / src
        fpath = fam / 'family.json'
        if not fpath.exists():
            continue
        data = json.loads(fpath.read_text())
        for t in data['tasks']:
            tests_path = fam / t.get('tests', '')
            if not tests_path.exists():
                tests_path = fam / 'tests' / ('test_%s.py' % t['id'])
            if not tests_path.exists():
                continue
            tests_src = tests_path.read_text()
            key = digest(t['spec'] + tests_src)
            if key in seen:
                duplicate_of.append({'id': t['id'], 'source': src, 'duplicate_of': seen[key]})
                continue
            seen[key] = '%s/%s' % (src, t['id'])
            score = scores.get(t['id'])
            item = {
                'id': t['id'],
                'source': src,
                'entry': t.get('entry'),
                'spec': t['spec'],
                'band': bands_override.get(t['id']) or band_for(score),
                'seed_score': score,
                'digest': key,
                'test_digest': digest(tests_src),
                'tests': tests_src,
            }
            (items_dir / ('%s.json' % t['id'])).write_text(json.dumps(item, indent=1))
            index.append({k: item[k] for k in ('id', 'source', 'entry', 'band', 'seed_score',
                                               'digest', 'test_digest')})

    # synthesised candidates carry their own reference solution and tests, so they enter as candidates
    for cand_dir in (out / 'candidates', out / 'candidates-hard'):
        if not cand_dir.exists():
            continue
        for f in sorted(cand_dir.glob('*.json')):
            c = json.loads(f.read_text())
            tests_src = c.get('tests', '')
            key = digest(c['spec'] + tests_src)
            if key in seen:
                duplicate_of.append({'id': c['id'], 'source': 'candidates', 'duplicate_of': seen[key]})
                continue
            seen[key] = 'candidates/%s' % c['id']
            score = scores.get(c['id'])
            item = {'id': c['id'], 'source': 'candidates', 'entry': c.get('entry'), 'spec': c['spec'],
                    'band': band_for(score) if score is not None else 'candidate',
                    'seed_score': score, 'digest': key,
                    'test_digest': digest(tests_src), 'tests': tests_src,
                    'parent': c.get('parent'), 'operator': c.get('operator')}
            (items_dir / ('%s.json' % c['id'])).write_text(json.dumps(item, indent=1))
            index.append({k: item.get(k) for k in ('id', 'source', 'entry', 'band', 'seed_score',
                                                   'digest', 'test_digest')})

    counts = {}
    for i in index:
        counts[i['band']] = counts.get(i['band'], 0) + 1
    manifest = {
        'built_from': list(SOURCES),
        'items': len(index),
        'bands': counts,
        'duplicates_rejected': len(duplicate_of),
        'duplicate_list': duplicate_of[:20],
        'index': index,
    }
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=1))
    print(json.dumps({k: v for k, v in manifest.items() if k not in ('index', 'duplicate_list')}))
    print('duplicates rejected:', len(duplicate_of))


if __name__ == '__main__':
    main()
