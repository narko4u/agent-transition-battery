#!/usr/bin/env python3
"""Repair bank tests whose assertions call a different function name than the task defines.

Eleven of the 110 hard items were unsolvable by construction: the spec says define `is_Power_Of_Two`,
the import line uses that name, and the assertions call `differ_At_One_Bit_Pos`. No model following the
spec could ever pass. The fix renames the callee in the assertions to the entry name, which is the
arbitrary part, and leaves the behaviour under test untouched.

Usage: python3 tools/fix_bank_names.py --family families/bank-hard [--apply]
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def callees(src):
    names = set()
    for line in src.splitlines():
        if line.strip().startswith('assert') or 'self.assert' in line:
            names |= set(re.findall(r'([A-Za-z_][A-Za-z0-9_.]*)\s*\(', line))
    return {n.split('.')[-1] for n in names} - {
        'assertEqual', 'assertTrue', 'assertFalse', 'assertIn', 'assertAlmostEqual', 'assertRaises',
        'assertIsNone', 'assertIsNotNone', 'assertNotEqual', 'assertGreater', 'assertLess'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--family', default='families/bank-hard')
    ap.add_argument('--apply', action='store_true')
    a = ap.parse_args()

    fam = ROOT / a.family
    tasks = json.loads((fam / 'family.json').read_text())['tasks']
    fixed, skipped = [], []
    for t in tasks:
        entry = (t.get('entry') or '').strip()
        path = fam / t['tests']
        src = path.read_text()
        called = callees(src)
        wrong = sorted(c for c in called if c != entry and c in src)
        if not entry or not wrong or entry in called:
            continue
        new = src
        for w in wrong:
            new = re.sub(r'(?<![\w.])%s(?![\w])' % re.escape(w), entry, new)
        try:
            compile(new, str(path), 'exec')
        except SyntaxError as e:
            skipped.append((t['id'], 'syntax: %s' % e))
            continue
        if callees(new) - {entry}:
            skipped.append((t['id'], 'still calls %s' % sorted(callees(new) - {entry})))
            continue
        fixed.append((t['id'], wrong[0], entry))
        if a.apply:
            path.write_text(new)

    print('fixed %d, skipped %d' % (len(fixed), len(skipped)))
    for row in fixed:
        print('  %s: %s -> %s' % row)
    for row in skipped:
        print('  SKIP %s: %s' % row)
    if not a.apply:
        print('dry run, pass --apply to write')


if __name__ == '__main__':
    main()
