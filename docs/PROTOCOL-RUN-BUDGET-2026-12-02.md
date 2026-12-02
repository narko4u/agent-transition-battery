# Run budget and pre-flight gate

2 December 2026 · Security Division, Empire Labs Pty Ltd

Eddie's correction: too many wasted runs. This note counts them, names the causes and fixes the protocol.

## What was wasted

Nineteen runs were executed or attempted in this lane. Nine produced no usable number.

| Run | Cost | Why it produced nothing |
|---|---|---|
| 9B weigh-off, attempt 1 | 65 min GPU | Thinking model spent the 320-token cap on reasoning, no code reached the extractor |
| 27B weigh-off, four attempts | about 5 hours GPU and a 7.63GB download | CUDA link failure in the remote build, never scored an item |
| Arena S2, four attempts | about 2 hours GPU | Data path, tokeniser, mixed precision, then dropped |
| 110 control, version 1 | 11 seconds | Missing dependency, discovered only at runtime |
| 110 control, version 2 | minutes | The fix did not take, discovered only at runtime |
| Routing pair, twice | about 75 min GPU | Sample of 20 cannot detect an effect below 28 points |
| Test-prompt pair | about 23 min GPU | Same defect and the defect being tested did not exist |

Two of those are instrumentation faults, three are dependency faults, two are statistically incapable by construction, one was a defect in my own diagnosis.

## The arithmetic that condemns the small runs

At 20 paired items with a discordance of 0.20, the minimum detectable effect is 28 points at 80 per cent power. Every 20-item comparison we ran was looking for 3 to 15 points. It could not have found them. Those runs were not null results, they were unanswerable questions.

At 110 items with the discordance we actually observe on this bank, 0.036, the detectable effect is 5.1 points. That is why the k=8 result stands and the 20-item routing results do not. The sample size was never a nuisance, it was the whole question.

To detect a 3-point effect at that discordance needs 315 paired items. We do not have them. Therefore anything we expect to move the number by 3 points is out of scope until the bank grows.

## Rules from here

1. **No run starts without an MDE.** `tools/mde.py --n N --disc D --effect E` returns non-zero if the predicted effect is below the design's floor. A run that fails that check is not scheduled, however cheap it looks.
2. **The standard comparison is 110 paired items.** Twenty-item arms are demos and are labelled as such, never reported as tests.
3. **A remote attempt is allowed only after the same code has produced a result locally** on a three-item canary that asserts a result file, a parsed extraction and a pass or fail. Plumbing is proven at home, measurement is bought remotely.
4. **Two failed attempts close the lane.** A question that fails twice on instrumentation is not retried a third time, it is closed with the failure written down.
5. **Every kernel prints one compact result line** at the end of stdout as well as writing its JSON, so a rate limit on file download cannot hide a finished run.
6. **One experimental question per week.** The queue is not a backlog to clear.

## What this changes in practice

The remaining plan is two comparisons, not ten. Recompute the k=8 selection on the repaired bank, which is already running and then test one mechanism that the literature predicts at eight points or more. If it lands under five points, it needs 315 items and waits until the bank grows.

The harness now carries the arithmetic to refuse work. That is the difference between a lab and a queue.
