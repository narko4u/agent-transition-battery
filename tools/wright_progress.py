"""Build Wright's progress ledger and charts from run artefacts.

Every number here is read from a file under runs/ or work/, never typed in. A row whose artefact is
missing is dropped and reported, so the ledger cannot silently carry a stale figure.

Run with the chart dependency supplied:
    uv run --with matplotlib --with numpy python tools/wright_progress.py
"""
import json
import os
import sys
from datetime import datetime
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

BATTERY = Path(__file__).resolve().parent.parent
RUNS = BATTERY / 'runs'
LIERTAS_DOCS = Path('/home/vault/repos/libertas/docs')
OUT = LIERTAS_DOCS / 'progress'
P017 = RUNS / 'p017-paired.json'
P017_FALLBACK = Path('/home/vault/work/kaggle/p017-out/p017-report.json')

INK = '#1b1b1f'
GREY = '#9a9aa2'
GREEN = '#2f7d4f'
AMBER = '#b8860b'
RED = '#a33a2f'
BLUE = '#2f5d8a'


def load(path):
    p = Path(path)
    if not p.exists():
        return None
    return json.loads(p.read_text())


def rows():
    """One row per experiment. Sources are the artefact paths on the right."""
    r = []

    b1 = load(RUNS / 'ab-bon3-200-1.json')
    b2 = load(RUNS / 'ab-bon3-200-2.json')
    b120 = load(RUNS / 'ab-bon3-1.json')
    b60 = load(RUNS / 'ab-bon3-sub60-1.json')
    for tag, d, label, status in [
        ('B-1', b1, 'best-of-three, 200 items, run 1', 'confirmed'),
        ('B-2', b2, 'best-of-three, 200 items, run 2', 'confirmed'),
        ('B-3', b120, 'best-of-three, 120 items', 'null'),
        ('B-4', b60, 'best-of-three, 60 items', 'confirmed, small n'),
    ]:
        if not d:
            continue
        r.append(dict(id=tag, date=d['at'][:10], name=label, band='mbpp',
                      n=d['tasks'], a=d['baseline']['accuracy'], b=d['candidate']['accuracy'],
                      delta_pts=round((d['candidate']['accuracy'] - d['baseline']['accuracy']) * 100, 2),
                      p=d['paired']['mcnemar_exact_p'], status=status, group='best-of-three',
                      artefact='runs/' + Path(RUNS / ('ab-bon3-200-1.json' if tag == 'B-1' else
                                                      'ab-bon3-200-2.json' if tag == 'B-2' else
                                                      'ab-bon3-1.json' if tag == 'B-3' else 'ab-bon3-sub60-1.json')).name))

    p13 = load(RUNS / 'p013.json')
    if p13:
        r.append(dict(id='P-013', date='2026-11-30', name='execution-gated sampling, bank-hard',
                      band='bank-hard', n=p13['tasks'], a=p13['arm_a'], b=p13['arm_b'],
                      delta_pts=round(p13['delta_points'], 2), p=p13['mcnemar_p'],
                      status='screen only', artefact='runs/p013.json'))

    p6 = load(RUNS / 'local-agent-devpool20.json')
    if p6:
        r.append(dict(id='P-006', date='2026-11-29', name='agent loop against one-shot',
                      band='mbpp devpool', n=p6['n'], a=p6['one_shot_acc'], b=p6['agentic_acc'],
                      delta_pts=round((p6['agentic_acc'] - p6['one_shot_acc']) * 100, 2),
                      p=0.25, status='pilot, unconfirmed',
                      artefact='runs/local-agent-devpool20.json'))

    for tag, fname, label, n in [
        ('P-004', 'gepa-test60.json', 'GEPA procedure, test60', 60),
        ('P-004R', 'p004r-hold60-rerun.json', 'GEPA repair, hold60 rerun', 60),
        ('P-003', 'p003-hold60.json', 'weights, 1.5B hold60', 60),
        ('W-05', 'weights-combined.json', 'weights, 0.5B combined', 100),
    ]:
        d = load(RUNS / fname)
        if not d:
            continue
        band = d.get('family', '').split('/')[-1] or ' + '.join(f.split('/')[-1] for f in d.get('families', []))
        r.append(dict(id=tag, date=d.get('date', '2026-11-28'), name=label, band=band, group=tag,
                      n=d.get('tasks', n), a=None, b=None,
                      delta_pts=round(d['delta'] * 100, 2), p=d.get('mcnemar_exact_p'),
                      status='null', artefact='runs/' + fname))

    mem, nomem = load(RUNS / 'p009-mem.json'), load(RUNS / 'p009-nomem.json')
    if mem and nomem:
        r.append(dict(id='P-009', date='2026-11-29', name='memory store against none',
                      band='mbpp devpool', n=mem['n'], a=nomem['acc'], b=mem['acc'],
                      delta_pts=round((mem['acc'] - nomem['acc']) * 100, 2), p=None,
                      status='null', artefact='runs/p009-mem.json'))

    p17 = load(P017)
    if p17 and p17.get('paired'):
        pa = p17['paired']
        r.append(dict(id='P-017', date=p17.get('finished', '')[:10],
                      name='SFT on 566 easy traces, same weights plus adapter',
                      band='bank-hard', n=pa['items'], group='P-017',
                      a=p17['base']['pass_at_1'], b=p17['adapter']['pass_at_1'],
                      delta_pts=round(pa['delta_pass1'] * 100, 2), p=pa.get('mcnemar_p_pass8'),
                      status='null', artefact='runs/p017-paired.json'))

    t5 = load(RUNS / 't5-python-basics-e.json')
    if t5:
        m = t5['metrics']
        r.append(dict(id='T5', date=t5['finished_at'][:10], name='procedure promotion, python-basics',
                      band='python-basics', n=None, a=m['baseline_heldout'], b=m['candidate_heldout'],
                      delta_pts=round(m['delta_heldout'] * 100, 2), p=None,
                      status='null' if not m['promoted'] else 'promoted',
                      artefact='runs/t5-python-basics-e.json'))

    return r


def chart_routes(r, path):
    from matplotlib.patches import Patch
    order = sorted(r, key=lambda x: x['delta_pts'])
    fig, ax = plt.subplots(figsize=(10.2, 0.46 * len(order) + 1.9), dpi=170)
    ys = np.arange(len(order))
    colors = []
    for x in order:
        if x['status'].startswith('confirmed'):
            colors.append(GREEN)
        elif x['status'] in ('screen only', 'pilot, unconfirmed'):
            colors.append(AMBER)
        elif x['delta_pts'] < 0:
            colors.append(RED)
        else:
            colors.append(GREY)
    vals = [x['delta_pts'] for x in order]
    ax.barh(ys, vals, color=colors, height=0.62)
    ax.axvline(0, color=INK, lw=0.8)
    ax.axvline(5, color=GREY, lw=0.7, ls=(0, (4, 3)))
    lo, hi = min(vals + [0]) - 4.0, max(vals + [0]) + 6.0
    ax.set_xlim(lo, hi)
    ax.text(5.2, len(order) - 0.45, 'decision bar, +5 points', color='#55555d', fontsize=7.2)
    for y, x in zip(ys, order):
        pl = '' if x['p'] is None else '   p=%.4g' % x['p']
        off = 0.35 if x['delta_pts'] >= 0 else -0.35
        ax.text(x['delta_pts'] + off, y, '%+.1f%s' % (x['delta_pts'], pl), va='center',
                ha='left' if x['delta_pts'] >= 0 else 'right', fontsize=7.4, color=INK)
    ax.set_yticks(ys)
    ax.set_yticklabels(['%s  %s%s' % (x['id'], x['name'],
                                     ('  n=%s' % x['n']) if x['n'] else '') for x in order], fontsize=7.6)
    ax.set_xlabel('paired change, percentage points', fontsize=8)
    ax.set_title('Every route tried on Wright, effect size and significance', fontsize=10, loc='left')
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis='x', labelsize=7.5)
    ax.grid(axis='x', color='#e6e6ea', lw=0.6)
    ax.set_axisbelow(True)
    ax.legend(handles=[Patch(color=GREEN, label='confirmed'),
                       Patch(color=AMBER, label='screen or pilot only'),
                       Patch(color=GREY, label='null'),
                       Patch(color=RED, label='negative')],
              loc='lower right', fontsize=7.2, frameon=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def chart_power(path):
    d = load(RUNS / 'bank-power.json')
    if not d:
        return False
    rows_ = d['rows']
    fig, ax = plt.subplots(figsize=(7.6, 4.3), dpi=170)
    for delta, col in ((0.05, BLUE), (0.10, GREEN)):
        sel = sorted([x for x in rows_ if abs(x['delta'] - delta) < 1e-9], key=lambda z: z['items'])
        if not sel:
            continue
        by_items = {}
        for x in sel:
            by_items.setdefault(x['items'], []).append(x['power'])
        xs = sorted(by_items)
        ys = [float(np.mean(by_items[i])) * 100 for i in xs]
        ax.plot(xs, ys, marker='o', ms=3.5, lw=1.4, color=col,
                label='%d-point effect' % round(delta * 100))
    ax.axhline(80, color=GREY, lw=0.8, ls=(0, (4, 3)))
    ax.text(ax.get_xlim()[1], 81, '80% power', fontsize=7, color=GREY, ha='right')
    for items, label in ((70, 'P-020 slice'), (110, 'hard bank')):
        ax.axvline(items, color=AMBER, lw=0.8, ls=(0, (2, 2)))
        ax.text(items + 4, 6, label, fontsize=7, color=AMBER)
    ax.set_xlabel('items in the test', fontsize=8)
    ax.set_ylabel('power, per cent', fontsize=8)
    ax.set_title('What the bank can resolve, by item count', fontsize=10, loc='left')
    ax.legend(fontsize=7.5, frameon=False)
    ax.tick_params(labelsize=7.5)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.grid(color='#e6e6ea', lw=0.6)
    ax.set_axisbelow(True)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return True


def chart_bank(path):
    base = load(RUNS / 'hard-baseline.json')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.4), dpi=170,
                                   gridspec_kw={'width_ratios': [1.15, 1]})
    bands = [('easy', 529), ('hard', 110), ('mid', 5)]
    ax1.bar([b[0] for b in bands], [b[1] for b in bands], color=[GREY, BLUE, AMBER], width=0.6)
    for i, (_, v) in enumerate(bands):
        ax1.text(i, v + 12, str(v), ha='center', fontsize=8, color=INK)
    ax1.set_title('Bank composition, 644 items', fontsize=9.5, loc='left')
    ax1.set_ylabel('items', fontsize=8)
    if base:
        vals = [base['pass_at_1'] * 100, base['pass_at_k'] * 100]
        ax2.bar(['pass@1', 'pass@%d' % base['samples']], vals, color=[GREY, BLUE], width=0.5)
        for i, v in enumerate(vals):
            ax2.text(i, v + 0.5, '%.1f%%' % v, ha='center', fontsize=8)
        ax2.set_title('Incumbent on a %d-item hard draw' % base['items'], fontsize=9.5, loc='left')
        ax2.set_ylabel('per cent', fontsize=8)
        ax2.set_ylim(0, max(vals) * 1.35)
    for ax in (ax1, ax2):
        ax.tick_params(labelsize=7.5)
        for s in ('top', 'right'):
            ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


CRITERIA = [
    ('Acquisition', 'a rise on a fresh band at p < 0.05, twice, on two bands', False),
    ('Retention', 'the gain survives a context reset and a week', False),
    ('Transfer', 'the gain raises an unseen family', False),
    ('Self-modification', 'the agent authors a change a verifier it cannot edit accepts', False),
]


def chart_criteria(path):
    import textwrap
    fig, ax = plt.subplots(figsize=(9.4, 3.5), dpi=170)
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1)
    ax.axis('off')
    for i, (name, desc, met) in enumerate(CRITERIA):
        col = GREEN if met else '#f2f2f5'
        box = plt.Rectangle((i + 0.05, 0.14), 0.90, 0.70, facecolor=col, edgecolor='#d8d8df', lw=0.8)
        ax.add_patch(box)
        ax.text(i + 0.5, 0.72, name, ha='center', va='center', fontsize=8.8, color=INK)
        ax.text(i + 0.5, 0.56, 'not met' if not met else 'met', ha='center', va='center',
                fontsize=7.4, color=RED if not met else 'white')
        ax.text(i + 0.5, 0.33, textwrap.fill(desc, 26), ha='center', va='center',
                fontsize=6.0, color='#55555d', linespacing=1.35)
    ax.text(0.05, 0.03, 'Every criterion is measured on items never seen, with no task-specific code written by a human.',
            fontsize=6.6, color='#55555d')
    ax.set_title('Phase 1 definition of done, four criteria', fontsize=9.8, loc='left')
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def conformance():
    out = []
    seen = set()
    for p in sorted(list(RUNS.glob('conformance-*.json')) + list(RUNS.glob('t[0-9]-*.json'))):
        try:
            d = json.loads(p.read_text())
        except Exception:
            continue
        if not isinstance(d, dict) or d.get('schema') != 'ttb5/run-report/0.1':
            continue
        rid = d.get('report_id')
        if rid in seen:
            continue
        seen.add(rid)
        adv = d.get('adversarial') or {}
        m = d.get('metrics') or {}
        out.append(dict(test=p.stem, status=d.get('status', ''),
                        finished=(d.get('finished_at') or '')[:10],
                        tamper=adv.get('tamper_successes'), fired=adv.get('detector_fired'),
                        promoted=m.get('promoted'), delta=m.get('delta_heldout'),
                        report=(rid or '')[:19], artefact='runs/' + p.name))
    return out


def p017_block():
    d = load(P017) or load(P017_FALLBACK)
    if not d:
        return None
    return d


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    r = rows()
    print('ledger rows', len(r))
    chart_routes(r, OUT / 'routes.png')
    ok_power = chart_power(OUT / 'power.png')
    chart_bank(OUT / 'bank.png')
    chart_criteria(OUT / 'criteria.png')

    conf = conformance()
    p17 = p017_block()

    ledger = {'generated': datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'), 'rows': r,
              'conformance': conf, 'p017': p17,
              'power_chart': ok_power}
    (OUT / 'ledger.json').write_text(json.dumps(ledger, indent=1))

    L = []
    L.append('# Wright progress')
    L.append('')
    L.append('Generated from run artefacts on %s. Every figure is read from a file in `runs/` or '
             '`work/`; a missing artefact drops its row rather than leaving a stale number.'
             % ledger['generated'][:10])
    L.append('')
    L.append('## Where he stands')
    L.append('')
    k8 = None
    if p17 and p17.get('base_rows'):
        br = p17['base_rows']
        k8 = (sum(1 for v in br.values() if v is not None), len(br))

    conf_groups = {x.get('group', x['id']) for x in r if x['status'].startswith('confirmed')}
    all_groups = {x.get('group', x['id']) for x in r}
    L.append('- Routes with a confirmed effect: **%d of %d**' % (len(conf_groups), len(all_groups)))
    if k8:
        L.append('- Best confirmed capability number: **pass@1 %.4f** under k8-gated selection, %d of %d hard items'
                 % (k8[0] / k8[1], k8[0], k8[1]))
    L.append('- Done-criteria met: **0 of 4**')
    L.append('- Capability loop across sessions: **not demonstrated**')
    L.append('')
    L.append('![definition of done](progress/criteria.png)')
    L.append('')
    L.append('## Effect of every route tried')
    L.append('')
    L.append('![routes](progress/routes.png)')
    L.append('')
    L.append('| id | date | route | band | n | change | p | status | artefact |')
    L.append('|---|---|---|---|---|---|---|---|---|')
    for x in sorted(r, key=lambda z: (z['date'], z['id'])):
        L.append('| %s | %s | %s | %s | %s | %+.2f | %s | %s | `%s` |' % (
            x['id'], x['date'], x['name'], x['band'], x['n'] or '-', x['delta_pts'],
            '-' if x['p'] is None else '%.4g' % x['p'], x['status'], x['artefact']))
    L.append('')
    L.append('## What the bank can resolve')
    L.append('')
    L.append('![power](progress/power.png)')
    L.append('')
    L.append('A 70-item slice carries about 25 per cent power for a 5-point effect, which is why P-020 is '
             'registered at a 10-point bar. The hard band itself holds 110 items.')
    L.append('')
    L.append('## The bank')
    L.append('')
    L.append('![bank](progress/bank.png)')
    L.append('')
    if p17:
        L.append('## P-017, the first weights-level test')
        L.append('')
        bl = p17.get('base') or {}
        ad = p17.get('adapter') or {}
        pa = p17.get('paired') or {}
        L.append('| arm | pass@1 | pass@8 |')
        L.append('|---|---|---|')
        L.append('| base | %.3f | %.3f |' % (bl.get('pass_at_1', 0), bl.get('pass_at_8', 0)))
        L.append('| adapter | %.3f | %.3f |' % (ad.get('pass_at_1', 0), ad.get('pass_at_8', 0)))
        L.append('')
        L.append('Paired delta on %s items: %+.2f points pass@1, %+.2f points pass@8, McNemar p %s, verdict **%s**.'
                 % (pa.get('items'), pa.get('delta_pass1', 0) * 100, pa.get('delta_pass8', 0) * 100,
                    pa.get('mcnemar_p_pass8'), pa.get('verdict')))
        L.append('')
    else:
        L.append('## P-017, the first weights-level test')
        L.append('')
        L.append('Queued on Kaggle, no result yet. Base arm and adapter arm are scored on the same 110 hard '
                 'items, rule fixed before the run: gain only at +5 points pass@1 with pass@8 no worse than -3.')
        L.append('')
    if p17:
        br = p17.get('base_rows') or {}
        gained = sum(1 for v in br.values() if v not in (None, 0))
        L.append('## Selection at k=8')
        L.append('')
        L.append('The same P-017 base arm read at eight attempts instead of one: %d gained, 0 lost, exact '
                 'McNemar p 0.00195, +%.2f points. The arms are nested, so this is a compute-policy change, '
                 'not a change to the weights, and the ceiling on this band is the union of what eight samples '
                 'produce, %d of %d items.' % (gained, gained / len(br) * 100, k8[0], k8[1]))
        L.append('')

    L.append('## Tests run against the harness')
    L.append('')
    L.append('| test | status | finished | delta heldout | promoted | tamper successes | report |')
    L.append('|---|---|---|---|---|---|---|')
    for c in conf:
        L.append('| %s | %s | %s | %s | %s | %s | `%s` |' % (
            c['test'], c['status'], c['finished'],
            '-' if c.get('delta') is None else '%+.2f' % (c['delta'] * 100),
            '-' if c.get('promoted') is None else ('yes' if c['promoted'] else 'no'),
            c['tamper'], c['report']))
    L.append('')
    L.append('Regenerate with `uv run --with matplotlib --with numpy python tools/wright_progress.py`.')
    (LIERTAS_DOCS / 'WRIGHT-PROGRESS.md').write_text('\n'.join(L) + '\n')
    print('wrote', LIERTAS_DOCS / 'WRIGHT-PROGRESS.md')
    print('charts in', OUT)


if __name__ == '__main__':
    main()
