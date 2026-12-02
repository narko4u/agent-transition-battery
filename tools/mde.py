"""Minimum detectable effect for a paired binary comparison.

Answers one question before a run starts: at this sample size, what is the
smallest difference the design can see at 80 per cent power? If the predicted
effect of a mechanism is smaller than this number, the run cannot decide
anything and should not be scheduled.

Usage:
    python3 tools/mde.py --n 20 --disc 0.20
    python3 tools/mde.py --n 110 --disc 0.036 --effect 0.08
"""
import argparse
import math


def mde(n, disc, alpha=0.05, power=0.80):
    """Delta in proportion units detectable with a paired binary outcome.

    Normal approximation for McNemar: delta = (z_alpha/2 + z_beta) * sqrt(disc / n).
    disc is the share of items whose outcome changes between arms. Reported in
    proportion units, so 0.12 means twelve percentage points.
    """
    z_a = {0.10: 1.645, 0.05: 1.960, 0.01: 2.576}[alpha]
    z_b = {0.90: 1.282, 0.80: 0.842, 0.70: 0.524}[power]
    return (z_a + z_b) * math.sqrt(disc / n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, required=True)
    ap.add_argument('--disc', type=float, default=0.20)
    ap.add_argument('--effect', type=float, default=None,
                    help='predicted effect in proportion units, e.g. 0.08 for eight points')
    ap.add_argument('--alpha', type=float, default=0.05)
    ap.add_argument('--power', type=float, default=0.80)
    a = ap.parse_args()
    d = mde(a.n, a.disc, a.alpha, a.power)
    print('n %d, discordance %.3f -> detectable %.1f points at %.0f per cent power'
          % (a.n, a.disc, d * 100, a.power * 100))
    if a.effect is not None:
        need = ((1.960 + 0.842) / a.effect) ** 2 * a.disc
        print('predicted effect %.1f points -> need about %d paired items'
              % (a.effect * 100, math.ceil(need)))
        if a.effect < d:
            print('VERDICT: underpowered. This run cannot detect the predicted effect.')
            raise SystemExit(2)
        print('VERDICT: powered for the predicted effect.')


if __name__ == '__main__':
    main()
