# Programme: the 4B on Charlie, indefinitely

**Decided by Eddie, 1 December 2026.** The 27B ternary is a ceiling probe, not a deployment. Wright stays on
Qwen3-4B-Instruct-2507 4-bit, local and capability comes from the harness rather than the weights.

## Why this is the right call

- 4B is already resident on Charlie and costs nothing per token. Charlie has 12GB of usable RAM and a 4GB
  card, so the 7.63GB ternary file is a test artefact, not a resident worker.
- Weights froze under D-023 until 29 December anyway, so weight work cannot produce a gain this month even
  if it were affordable.
- Two parameter classes of evidence say the same thing: 9B tied the 4B at 110 items, p 0.81. The binding
  constraint is what surrounds the model, not the model.
- The literature says the same. Rules rescue never-solved items at 44 per cent against 25 per cent for
  weights and weights hold always-solved items at 95 per cent against 87 per cent for rules, so the two
  layers do different jobs and we are missing one of them.

## Incumbent, measured

k8-gated selection on the 110 hard items: pass@1 0.1182, pass@3 0.1455, pass@8 0.2000. Selection at eight
samples is verifier-assisted, so it is an upper reference for what the bank can yield, not a harness result.
The harness result to beat is 0.1182 at one attempt.

## Milestones, in order, each gated before the next

**M1 Failure routing.** Every failed attempt gets a signature and one of four classes: syntax, API misuse,
logic error, runtime error. The repair prompt is conditioned on the class rather than the raw traceback.
Accept: pass@1 above 0.1182 on the dev slice with McNemar p below 0.05.

**M2 Non-regressive gate.** Every harness candidate is scored on the always-solved slice as well as the
never-solved slice. A candidate that buys hard-band gains by losing easy-band items is rejected regardless
of its aggregate.
Accept: no loss on the easy slice beyond noise and the same for each later milestone.

**M3 Cost accounting.** Tokens, wall clock and steps recorded per task, with a hard ceiling that keeps a run
inside Charlie's headroom. The target is indefinite operation, so a gain bought with unbounded retries is
not a gain.
Accept: a full 110-item run inside the ceiling, with the per-task distribution published.

**M4 Library reuse.** Solved sub-patterns stored against the failure signature they resolved, retrieved by
signature rather than by task similarity. Task-similarity priors already measured worse, 0.617 against
0.667, so the index is the failure, not the task.
Accept: the hint path beats the no-hint path on dev, paired, p below 0.05.

**M5 Adaptive budget.** Extra samples only where the self-test pass ratio says the attempt is close, so
retries concentrate where they can pay.
Accept: same pass@1 as a flat eight-sample policy at lower token cost or better pass@1 at the same cost.

## Discipline

- One variable per run. Harness changes never ship alongside a substrate change.
- Dev slice first, held-out confirm second, exact McNemar on paired items.
- A null is written down and the route is closed, so nobody spends a second week on it.
- Every harness edit gets a line in the skill ledger when it touches the agent's own skills and a decision
  note when it touches Wright.

## What the 27B run still buys us

A ceiling number on the same 110 items. If it clears five points at pass@3 it tells us the bank can be
solved and the 4B is leaving something on the table, which is an argument for harness effort rather than a
reason to buy GPUs. If it ties, the bank is the constraint and the next month goes to the bank, which is a
different programme.
