# Evaluation bank specification

Derived 29 November 2026 from simulation, not from preference. Reproduce with
`python3 tools/bank_power.py`, raw output at `/home/vault/work/bank-power.json`.

## What the arithmetic says

The battery compares two arms on the same items, so the test is an exact McNemar on discordant pairs.
Power depends on the size of the difference, how often the two arms disagree at all, and the number of
items. Simulation, 1200 runs per cell:

| items | discordance 0.12 | 0.15 | 0.20 |
|---|---|---|---|
| 60 | 0.09 | 0.08 | 0.08 |
| 100 | 0.24 | 0.17 | 0.13 |
| 200 | 0.53 | 0.37 | 0.32 |
| 400 | 0.79 | 0.70 | 0.58 |
| 600 | 0.94 | 0.86 | 0.77 |
| 800 | 0.98 | 0.96 | 0.86 |

Columns are power to detect a true five-point difference at p < 0.05. The false positive rate with two
identical arms stayed between 0.02 and 0.04 across those sizes, so the test is not liberal.

## What that means for our own record

A sixty-task family has roughly eight per cent power against a five-point difference. Every null we have
published at that size is therefore a statement that no large effect is visible, not a statement that the
effect is absent. The paper should say so in exactly those words, and until it does, our nulls are being
read as stronger than they are.

Ten points at sixty items is 30 to 57 per cent power depending on discordance, which is still weak but
enough to explain why the best-of-three result at plus 8.0 and plus 10.5 on two hundred items was the only
reproducible win in the record.

## Specification

- Eight hundred items minimum, which gives 86 to 98 per cent power for five points.
- Three difficulty bands, assigned by what the seed solves: easy above 0.85, middle 0.35 to 0.85, hard
  below 0.35. Bands matter because a saturated band cannot show a gain and an impossible band cannot
  either.
- One frozen band of two hundred, never used for development, used only for confirmation. If a result
  needs the frozen band twice, the second run has to be a fresh band or the result is not confirmed.
- Rotating subset of four hundred per evaluation, drawn without replacement across runs so an item cannot
  be memorised by repetition. Item-level results are stored, so any two arms remain paired.
- Root custody: items and tests live in a root-owned directory the candidate cannot read. The scorer
  returns counts only, never per-item pass or fail, so the candidate cannot hill-climb item by item.
- Every item carries its provenance and a digest, so a silent test edit is detectable.
- The instrument's own gate: two scripted arms with a planted ten-point difference must come back
  significant, and two identical scripted arms must come back null. Run that before any model touches it.

## What is not yet decided

Where the eight hundred items come from. The pool of 427 MBPP tasks we already hold, plus 307 devpool tasks,
is not enough on its own once bands are balanced and the frozen band is carved out. MBPP is also public, so
every model has seen it. Synthesising harder variants from the pool is the likely route, which is the same
machinery Absolute Zero uses for self-play, so the two stages share code rather than duplicating it.
