# What this suite can and cannot see

Four protocols were measured against the same forty tasks, same model, temperature 0, same
prompt on both arms. The question was how much of an A/B result is noise.

| Protocol | Same-prompt accuracy | Spread | Tasks that flipped |
|---|---|---|---|
| one run per arm, pass or fail | 0.800, 0.880, 0.860, 0.860, 0.840 | sd 0.030 | 5.7 of 50 |
| majority of three, pass or fail | 0.860, 0.840 | range 0.020 | 3.0 of 50 |
| partial credit, one test per case | 0.875, 0.825 | sd 0.035 | 3.0 of 40, mean gap 0.075 |

Three findings.

1. Temperature zero is not deterministic. The same prompt produced different code often enough
   to flip eleven percent of task outcomes.
2. Majority voting halves the flips at three times the cost. It buys quiet, not power.
3. Partial credit does not help here, because the failures are wholesale. A wrong function fails
   every case, so the score is almost binary anyway.

## The protocol this implies

A promotion decision needs three runs per arm, majority of three per task and a candidate mean at
least two standard deviations above the baseline mean measured the same way. On forty tasks that
is roughly a seven point effect to clear the bar, at about 0.22 US dollars per decision.

Anything smaller needs more tasks, not a cleverer statistic. Fifty tasks cannot see five points
and no amount of analysis changes that.

## The adopted procedure is not immune

On 27 November the same configuration, `bon3`, scored 0.8167 and 0.9000 on the same sixty tasks
inside one hour. Eight points apart with nothing changed. Any comparison that treats a single
run of a five point effect as a finding is measuring that spread, not the effect.

## Weight-level transfer, sixty plus sixty held-out MBPP tasks

The sixth route in the M2 attempt was not text. A LoRA adapter was trained on the first 120 MBPP
tasks and evaluated on tasks 61 to 120 and 0 to 59, neither of them in the training split.

| Set | Base | Tuned | Delta | Up | Down |
|---|---|---|---|---|---|
| tasks 61 to 120 | 25/60 | 28/60 | +5.0 | 9 | 6 |
| tasks 0 to 59 | 26/60 | 27/60 | +1.7 | 6 | 5 |
| combined | 51/120 | 55/120 | +3.3 | 15 | 11 |

Exact McNemar on the 26 discordant pairs gives p 0.557. The first set alone looks like a five-point
gain and is not one; that is the same small-sample trap as the earlier sixty-task procedure run and
it is the reason the second set was run before anything was claimed.

Reproduction needs no API spend: `python3 tools/eval_local.py --family families/mbpp-hold60`.

### Counterbalanced replication (Senti's defect 2)

The first run loaded and scored the base arm before the tuned arm, so cache warm-up and load order
could have favoured one side. Repeated on tasks 0 to 59 with the order reversed, tuned arm first, in
a fresh process:

| Order | Base | Tuned | Delta |
|---|---|---|---|
| base first | 26/60 | 27/60 | +1.7 |
| tuned first | 26/60 | 27/60 | +1.7 |

Identical to the task. The order effect is zero on this set, the measurement is order-invariant and
the null stands on both orderings. A replication that returns the same numbers is the only cheap
defence against an order confound and it costs nothing here because the model already ships.

## 1.5B, same tasks: capacity helped, the update hurt

Same 120 held-out tasks, same tests, same procedure. Qwen2.5-Coder-1.5B with a LoRA trained on the
same 307 solutions.

| Model | Base | Tuned | Delta |
|---|---|---|---|
| 0.5B | 51/120 (0.425) | 55/120 (0.458) | +3.3 |
| 1.5B | 68/120 (0.567) | 61/120 (0.508) | -5.8 |

Two findings and the second is the important one.

1. Capacity is not the binding constraint. The 1.5B base is 14 points better than the 0.5B base on the
   same tasks. The substrate improved exactly as expected.
2. The update made a stronger model worse: 10 tasks improved, 17 regressed, exact McNemar p 0.248. Three
   epochs at 2e-4 on 307 examples is enough to drift a model away from the behaviour the tests reward.

So the failure was never "the model is too small to learn". It is that a small, narrow supervised set
moves the model in the wrong direction. The next questions are about data and update strength, not
parameters.

## The update rule was wrong, not the substrate

Gentler training (one epoch, lr 1e-4) also failed: hold60 base 0.5833, tuned 0.5167, minus 6.7 points,
3 improved, 7 regressed. One epoch at a tenth of the learning rate is 0.97 training loss, so the model
underfits the data and still loses capability.

A direct probe of three tasks explains it. Outputs are well-formed code in both arms, so nothing is
lost to parsing. What changed is the approach:

| task | base | LoRA |
|---|---|---|
| mbpp_2 | `list(set(list1) & set(list2))` | `[e for e in list1 if e in list2]`, duplicates survive, test fails |
| mbpp_4 | `heapq.nlargest(n, numbers)` | `sorted(heapq.nlargest(n, numbers), reverse=True)` |

The adapter taught the model the style of 307 solutions, terse code with no intermediate reasoning and
that style replaced the base model's habit of reasoning toward a correct answer. Supervised imitation of
solutions is the wrong update rule here. It optimises resemblance to the training answers, not
behaviour the hidden tests reward.

This is the distinction SIA makes in its own framing: their weight lever is reinforcement on task
feedback, not supervised imitation. Our six routes have all been imitation, prompt engineering or
selection. None of them has ever optimised the thing that is actually scored.

## RLVR at 80 tasks: almost a no-op and that is the finding

First run of reinforcement on task feedback rather than imitation. 80 training tasks, four samples each,
scored by executable tests, group-relative advantage, 1e-4, one epoch.

- 18 gradient steps in 49 minutes, because 38 tasks produced no passing sample and 24 produced four of
  four. Both are flat groups and carry no learning signal.
- Held-out: base 0.5833, tuned 0.5667, delta minus 1.7 points, **0 improved and 1 regressed**.

Compare the supervised runs on the same model and tasks: minus 5.8 and minus 6.7 points, with 10 and 3
tasks improved. RLVR left the model nearly untouched. One task moved out of sixty.

That is the useful result. Optimising the scored behaviour did not damage the model the way imitating
307 solutions did, which supports the diagnosis that the harm came from style imitation. It also shows
the real limit at this budget: 18 update steps is not training, it is a nudge.

To get a real test we need update steps in the hundreds. The Colab T4 run at 200 tasks produces roughly
100. Anything beyond that means multiple epochs over the mixed-outcome tasks or a reward that is not
binary pass/fail so that more samples carry signal.

## P-004: GEPA prompt evolution, dev to held-out

GEPA (MIT, `gepa-ai/gepa`) evolved the solver instruction against executed tests on
`mbpp-practice60`, a dev family with zero overlap with the training pool, hold60 or test60.
Seed 0.6333, best 0.7333 after 933 calls, 47 minutes, $0.2567. The evolved text is output
hygiene: no fences, no prose, exact function name, never empty.

| family | base | tuned | delta | up | down | exact p |
|---|---|---|---|---|---|---|
| practice60 (dev, optimised) | 38/60 | 44/60 | +10.0 | - | - | - |
| mbpp-hold60 | 38/60 | 39/60 | +1.7 | 5 | 4 | 1.0000 |
| mbpp-test60 | 36/60 | 38/60 | +3.3 | 5 | 3 | 0.7266 |
| combined held-out | 74/120 | 77/120 | +2.5 | 10 | 7 | 0.6291 |

Verdict under P-004: **fail**. It needed +5 points and p < 0.05 on hold60.

The decay is six to one. Ten points on the family it optimised, one and a half points on a sibling
sixty from the same benchmark. Both held-out directions are positive and neither is significant, so
the honest reading is "no detectable transfer", not "slightly better".

This is the third route to give the same shape: supervised weights (+3.3 on 120, p 0.557), RLVR
weights (-1.7, 0 of 60 improved) and now reflective prompt evolution (+2.5 on 120, p 0.629).
Every gain has been on the surface being optimised and has not crossed to the surface being tested.

## Correction: P-004 was optimised on the evaluation family

Recorded 2026-11-28, after the run and before publication.

`families/mbpp-practice60` is `families/mbpp-hold60`: identical task ids, identical order,
sixty of sixty. I had verified that the *weight training pool* was disjoint from the evaluation
families and reported that as if it also covered the GEPA dev family. It did not.

Consequences, stated plainly:

- The GEPA dev score and the hold60 result are the same sixty tasks. The hold60 arm is in-sample.
- The only genuinely held-out family in P-004 was test60, where the evolved instruction went
  36/60 to 38/60, +3.3, five up and three down, exact p 0.7266.
- Therefore P-004 is void as a transfer test and must not be quoted as one. The surviving claim
  is narrower and still negative: on the only unseen family, the gain was 3.3 points and not
  significant.

Second defect found in the same audit: DeepSeek Flash spends its whole allocation on internal
reasoning at small `max_tokens` and returns an empty completion with `finish_reason=length`.
At 900 tokens, 16 of 60 base failures and 17 of 60 test60 base failures were import errors, which
is what an empty answer looks like once it reaches the scorer. Both arms in P-004 were affected
equally, so the comparison survived, but the absolute rates were depressed and the noise inflated.

Fixes now in the tooling: `tools/lm.py` retries once at triple budget when content is empty and
counts the retries; every report carries `empty_completions`; dev families must be compared by
task id against every evaluation family before a run, not after.

The new dev pool is `families/mbpp-devpool`, built from MBPP tasks 120 and above in mbpp-basics,
307 tasks, verified zero overlap with hold60 and test60. It is scored once with the seed
instruction so that tasks the model already solves can be filtered before any search.

## P-003: three passes of reinforcement on executed tests and it still does not hold

Preregistered at `5406a88` before the run. Rule: hold60 at least 5 points above base with exact
McNemar p under 0.05 and test60 no worse than base by more than 2 points. Cap $0.00, free Colab.

Training: 200 MBPP tasks, four samples each, three passes, 600 task visits, 202 gradient steps,
130 minutes on a T4. The telemetry is the interesting part: 398 of the 600 visits were skipped
because all four samples returned the same reward and there is no gradient when every sample agrees.
`solved_any` 387, `solved_all` 185.

| family | base | tuned | delta | improved | regressed | exact p |
|---|---|---|---|---|---|---|
| mbpp-hold60 | 35/60 (0.5833) | 37/60 (0.6167) | +3.3 | 5 | 3 | 0.7266 |
| mbpp-test60 | 33/60 (0.5500) | 31/60 (0.5167) | -3.3 | 2 | 4 | 0.6875 |

Verdict: **fail on both clauses.** The hold60 gain is 3.3 points, below the declared 5 and not
significant. test60 moved the wrong way by 3.3 points, breaching the no-sign-flip guard.

Per-task ledgers were not retrieved before the Colab session closed, so these reports carry aggregates
and say so in `evidence`. That is a defect in our run discipline, not in the result.

Three things this tells us, none of which is about the optimiser:

1. Two thirds of the training visits produced no learning signal at all. Group-relative reinforcement
   on a pool the model already half solves mostly samples agreement, not disagreement.
2. The pool is too easy. `solved_any` was 64.5 per cent, so the model can reach two thirds of it
   unaided and the remaining third is where it flips.
3. Sixty-task families cannot resolve three points. Five of sixty up and three down is what noise
   looks like at this sample size and it was also what SM-004 looked like before we measured the
   noise floor at sd 0.030.

## Dev-pool saturation audit: the seed solves 72 per cent of the spare pool

The 307 MBPP tasks outside the weight training pool and outside both evaluation families were scored
once with the seed instruction, using the fixed client. 220 of 307 passed, 0.7166, 13 empty
completions after retry, $0.209 and 15.2 minutes.

Of the 87 failures, 79 scored zero on the dense metric, four scored 0.67, three 0.33 and one 0.25.
A zero here is not a formatting failure: the code imports and runs, then fails the first assertion.
Dense scoring was supposed to give an optimiser a slope to climb on partly correct answers. There are
eight such answers in the whole pool.

So the pool offers a prompt optimiser almost nothing. It is saturated on the tasks the model can do
and on the tasks it cannot do the failure is logic rather than comprehension. Instruction text cannot
supply logic.

This also explains GEPA v1 exactly. Its dev gain was output hygiene, because hygiene was the only
defect in reach. When the failures are wrong algorithms, the lever has no purchase. That is a
statement about the lever, not about GEPA's implementation.

`families/mbpp-devhard` exists, 60 tasks, verified zero overlap with both evaluation families. It is
kept as the honest record of what the failures look like, not used as a dev family for instruction
search, because an all-zero dev set gives a search nothing either.

## P-004R: the GEPA gain was the instrument's bug, not the optimiser's insight

Preregistered at `1123c77` before the run. Same two frozen families, same instruction pair, same rule
as P-004. One change: the solver budget is 3000 tokens and the client retries when a completion comes
back empty, so the model can no longer answer nothing and be scored wrong.

| run | family | base | tuned | delta | improved | regressed | exact p |
|---|---|---|---|---|---|---|---|
| P-004 | hold60 | 38/60 (0.633) | 39/60 (0.650) | +1.7 | 5 | 4 | 1.0000 |
| P-004R | hold60 | 52/60 (0.867) | 51/60 (0.850) | -1.7 | 0 | 1 | 1.0000 |
| P-004R repeat | hold60 | 52/60 (0.867) | 47/60 (0.783) | -8.3 | 0 | 5 | 0.0625 |
| P-004 | test60 | 36/60 (0.600) | 38/60 (0.633) | +3.3 | 5 | 3 | 0.7266 |
| P-004R | test60 | 47/60 (0.783) | 47/60 (0.783) | 0.0 | 1 | 1 | 1.0000 |

Verdict: **fail.** No gain on hold60 in either replication and exactly no change on test60.

Two things follow and they are the most useful results in this document.

First, the seed instruction was worth 14 more tasks on hold60 and 11 more on test60 than P-004
measured. Every one of those was an empty completion scored as a wrong answer. The base rate for this
model on MBPP was 0.867 and 0.783 all along, not 0.633 and 0.600.

Second, the GEPA dev gain of 10 points was produced by an instruction whose content was "never return
empty, no fences, no prose, exact function name". That is a description of the defect. The optimiser
did not find a better way to solve tasks. It found the harness's empty-completion hole and plugged it,
because the harness rewards anything that turns a blank into code, whether or not the code is right.

Once the hole is closed in the client, that instruction is worth nothing: minus 1.7 and minus 8.3 on
the family it was evolved on and dead level on the family it never saw. A prompt optimiser optimises
whatever the instrument measures, including the instrument's own faults.

P-005 is therefore not run. Its five fixes were aimed at an optimiser that was never the problem and
the dev pool audit shows the remaining failures are logic failures with no prompt-shaped slope to
climb.

## Baseline: a local 4B on the same held-out family

Added for the record because it is the cheapest reference point we have. Qwen3-4B-Instruct-2507 at
4-bit on Charlie, greedy decoding, same sixty tasks: 43/60, 0.7167, twelve minutes, 9.4 tokens per
second, 2.54 GiB peak.

Against deepseek-flash at 52/60 and 0.867 on the same family, a local model that fits this card is
nine tasks behind and four times slower. That is the measured reason the battery keeps using the API
model for anything it reports and the reason the local weights lane stays at 1.5B where training is
possible at all. Report: `runs/local-4b-hold60.json`.

## P-006: a local 4B that closes a loop

Preregistered rule: the agent must beat its own one-shot pass rate by at least ten points on twenty
devpool tasks, without ever seeing the grader tests. Run 2026-11-29, Qwen3-4B-Instruct-2507 at 4-bit
on the RTX 2050, free, 23.3 minutes, 2.59 GiB peak.

| arm | passed | of | accuracy |
|---|---|---|---|
| one-shot, greedy | 11 | 20 | 0.550 |
| agentic: 3 samples, own tests, select, 1 repair | 14 | 20 | 0.700 |

Delta +15.0 points, 3 tasks up, 0 down, exact McNemar p = 0.2500. The pilot rule clears at ten points;
the significance bar was never meant to clear on twenty tasks, which is why the confirmation run is the
sixty-task family at p < 0.05.

Two things worth recording rather than smoothing over.

The one-shot arm scores 0.550 here against 0.717 for the same model on `mbpp-hold60`. The devpool is the
harder family, which is why it was the right place to look for a slope.

And the loop is doing selection, not magic. Three sampled attempts with no selection would have scored
whatever the samples happened to contain. The gain comes from executing code and choosing, which is the
cheapest form of verification we have.

## P-007, P-008, P-009: case memory, three failures and what each one taught

The idea was simple enough: keep a store of attempts, and when a task fails the same way as a previously
solved one, show the model the body that fixed it. Three runs, three different reasons it did not work.

| run | design | result | reason |
|---|---|---|---|
| P-007 | store, one lookup, 2 repair rounds | 11/20 against 14/20 for the bare loop | repairs overwrote correct programs |
| P-008 | monotone repair, signature from the exception message | 13/20 both arms, 0 hints | every `AssertionError` has an empty message, so the key was the constant `AssertionError|` |
| P-009 | signature from the failing assert shape, store trained on tasks 0-20, measured on 20-40 | 17/20 both arms, 0 hints | the key names the task's own function, so no two tasks can ever share one |

Store audit for P-009: 40 cases, 16 passed after a repair and carry a usable signature, 14 passed first try
and carry none, 10 failed, 6 distinct failure signatures, and every one of them embeds its own entry point.

`AssertionError|assert dog_age(N) == N` can only ever be produced by a task about dogs. That is not a bug to
patch, it is the structure of the key. A coarser key, for example the exception class plus operand types,
would collide more often, but the hint it retrieves then says almost nothing, and the earlier measurement of
generic lessons was a null with a 10-point loss in one arm.

Verdict: error-grounded hint transfer is parked. It needs either a store of hundreds of verified cases with
a semantic key and a learned retrieval step, or it needs to stay parked. String keys on assert shapes are not
a memory, they are an index of one task each.

One incidental measurement worth keeping: identical code scored 13/20 on tasks 0-20 and 17/20 on tasks 20-40
of the same family. Twenty-task blocks differ by twenty points in difficulty, which is the quantitative case
for the evaluation bank.

## Synthesis: difficulty is not linguistic

Two synthesis passes attempted to fill the empty middle band. Both failed in the same direction.

| direction | parents | accepted | seed solved | landed |
|---|---|---|---|---|
| extend easy parents, four operators | 60 | 109 of 111 | 108 of 111 (0.973) | all easy |
| descend from hard parents, three operators | 45 | 70 of 70 | 67 of 70 (0.957) | all easy |

Final bank distribution after 644 items: 529 easy, 110 hard, 5 middle.

The operators were not careless. Easy parents were made harder by adding explicit edge cases, changing the
return type, forbidding the obvious route and composing two steps. Hard parents were made easier by removing
one source of difficulty, reducing to the natural sub-case and shrinking the input domain. In both directions
roughly ninety-six per cent came back inside the seed's comfort zone.

The explanation is in the earlier devpool audit: seventy-nine of eighty-seven failures are wrong algorithms
rather than formatting. Difficulty in this family lives in whether the model knows the algorithm, and wording
does not change that. A task either needs an idea the model has or it does not. Rewording moves the prose and
leaves the idea where it was.

Two consequences worth stating plainly.

A middle band cannot be manufactured by rewording public benchmark tasks. It needs items whose algorithm sits
at the edge of the model's knowledge, which means a generator that knows the algorithm and can control its
complexity, not one that knows the wording.

And a middle band is not required to measure progress. The 110 hard items support a continuous metric instead
of a binary one: partial credit from the tests that pass, and attempts-to-solve over k samples. A route that
moves partial credit on tasks the model fails outright is showing a real gradient, which is exactly the signal
a saturated easy band cannot give.

Recorded so the next synthesis attempt starts from the algorithm, not the adjectives.

## M0: the hard band has a slope, and the labels were wrong

Run 2026-11-29 on the 110 items our single-shot scorer had labelled hard. Three samples per item, greedy
first then temperature 0.8, capped at twenty cents and stopped at item 100.

| metric | value |
|---|---|
| items measured | 100 |
| pass at first attempt | 15 |
| pass within three attempts | 21 |
| mean attempts when solved | 1.33 |
| spend | 0.2015 USD |
| wall clock | 38.5 minutes |

Two findings, one of them uncomfortable.

The useful one: the band is not a floor. Twenty-one of a hundred items can be solved, and six of those only
after the first attempt fails, which is the slope we needed. A route that raises pass@3 without raising pass@1
is showing a real gradient rather than luck.

The uncomfortable one: fifteen items labelled hard were solved on the first attempt. Their label came from a
single-shot sweep with a different prompt, token budget and decode setting from the harness that measures now.
Difficulty is harness-relative, so a band assigned by one scorer and measured by another is a fiction, and we
had 110 of them.

Fix: bands are now assigned by the harness that measures, using attempts. Solved first try is easy, solved on a
later sample is middle, never solved in three is hard. Rebanded to 544 easy, 89 hard, 11 middle across 644
items. The middle band now exists and it was earned by measurement instead of manufactured by wording, which is
the only way it was ever going to be real.

## The null-arm rule, and the first honest agent test

Every family we owned could be passed one-shot, which makes it a model test. The rule that follows from that:
an item counts as an agent test only if a bare model, with no tools and no execution, fails it.

Three sets were built against that rule. Each has a null arm (no tools) and an agent arm (writes code, the
code is executed, the printed value is the answer). Truth is computed in Python, so no answer is hand-typed.

| set | items | null arm | agent arm | delta |
|---|---|---|---|---|
| small, textbook constants | 12 | 7 (0.583) | 11 (0.917) | +0.333 |
| deep, famous constants | 10 | 4 (0.400) | 8 (0.800) | +0.400 |
| arbitrary parameters | 10 | 0 (0.000) | 9 (0.900) | +0.900 |

The first two sets fail the rule and are demoted to model tasks. A model can recall pi(10^7) or the hundred
thousandth prime, because those are published. It cannot recall the 123456th prime or the digit sum of 4321
factorial, because nobody writes those down. **Memorisation is the escape hatch, and arbitrary parameters close
it.**

Spend for all three pilots: three cents. The arbitrary set cost 0.0106 USD and took 2.6 minutes.

Two defects were caught by running it, both mine. The sandbox lacked Python's big-integer digit limit, so two
factorial tasks produced no output at all. And the Catalan truth value omitted the division by n + 1, which
made a correct model answer look wrong; the model was right and my published truth was wrong, verified
independently before the fix.

What this gives Phase 1 is a floor and a ceiling on the same items: zero without tools, nine of ten with them.
Any route that raises the null arm is measuring the model. Any route that raises the agent arm is measuring the
loop. That distinction did not exist in this repository before today.

## Weigh-off on the hard band: P-011 screen, 29 November 2026

Same thirty items from `bank-hard`, same prompt text, same decode, same grader. The only variable is the
weights. Three samples per item, pass@1 is the first attempt, pass@3 is any of the three.

| model | pass@1 | pass@3 | minutes | peak GiB | load minutes |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | 0.167 | 0.200 | 24.9 | 2.55 | 2.3 |
| Qwen/Qwen3.5-4B | 0.133 | 0.200 | 42.2 | 3.03 | 7.9 |
| microsoft/Phi-4-mini-instruct | 0.100 | 0.100 | 15.7 | 2.82 | 9.1 | instrument artefact, see below |

**Verdict: the incumbent holds the seat.** Qwen3.5-4B matches at pass@3 and loses at pass@1, so it fails the
rule before confirmation. Phi-4-mini is behind on both counts and its extra samples never once rescued a
failure, 0.100 to 0.100.

**Two things to read carefully.**

First, this is a screen. Thirty items is 3.3 points per item, and P-011 requires confirmation on the remaining
fifty-nine before a seat change. No seat changed, so no confirmation run is needed: the rule only has to be
satisfied by a challenger, not by the incumbent.

Second, the Phi result is provisional because of a known defect. `tools/weigh_off.py` builds a ChatML prompt
for every model, and Phi-4-mini expects its own template. A wrong template makes a model look worse than it is,
which is the same failure this document warns about elsewhere. The probe confirms it. With the ChatML prompt Phi returned no code fence at all, only a rambling and broken
expression that the extractor then treated as code. With its native template, same task and same weights, it
returned a clean fenced function.

So the Phi row is an instrument artefact and is not a measurement of Phi. It is also the third defect this
week of the same kind: the tool was trusted because it ran, not because it had been checked against a known
case. `tools/weigh_off.py` now calls the tokenizer's own chat template for every model and records which
template was used in the result file. The three-model screen is being rerun with that fix, and the numbers
above will be replaced by `runs/wo2-*.json` when it finishes.

**What this says about the 4B class.** On genuinely hard items, three current 4B models land between 0.10 and
0.17 at pass@1. The class is not close to the task. Extra samples buy almost nothing, which points at failures
of reasoning rather than failures of sampling, and that is the gap a harness has to close if it can be closed
at all.

## Weigh-off rerun with per-model templates, 30 November 2026

The first screen forced one ChatML prompt on every model. The rerun uses each tokenizer's own template and
records which one was used.

| model | template | pass@1 | pass@3 | minutes | peak GiB |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B-Instruct-2507 | native | 0.167 | 0.200 | 24.3 | 2.55 |
| Qwen/Qwen3.5-4B | native | 0.000 | 0.033 | 60.7 | 3.03 |
| microsoft/Phi-4-mini-instruct | native | 0.067 | 0.133 | 6.8 | 2.81 |

**Verdict unchanged: the incumbent holds.** But two of the three rows need a note, and the second one is a
defect of the same family as the first.

Phi recovered from 0.100 and 0.100 to 0.067 and 0.133 once its own template was used, which confirms the first
row was an instrument artefact rather than a model result. Its pass@1 is still below the incumbent.

Qwen3.5-4B collapsed to 0.000 at pass@1, and the cause is not capability. Its native template opens a thinking
block, and with the 320-token budget used for every model it spends the entire budget reasoning and never emits
code. The probe on one task shows the mechanism directly: at 320 tokens, no fence at all; at 900 tokens, a
complete `<think>` block followed by a correct fenced function.

So the honest reading is:

- with thinking disabled or bypassed, Qwen3.5-4B scored 0.133 at pass@1 and 0.200 at pass@3 in the ChatML run
- with thinking enabled it needs at least 900 tokens per attempt, which at our measured speed is about 100
  seconds per sample, or roughly 75 minutes for the same thirty items at one sample each
- at the budget where it produces anything at all, it is several times more expensive than the incumbent for
  the same or worse measured accuracy

**The general lesson, now twice measured: a comparison across model families measures the harness unless the
token budget and the template are part of the model's card.** Both are recorded in the result files from now on.
For Qwen3.5-4B specifically, the card must say thinking mode requires 900 plus output tokens, which our card
cannot afford at 9.4 tokens per second.

## P-013: execution-gated sampling on the hard band, 30 November 2026

Wright, Qwen3-4B-Instruct-2507 at 4-bit on Charlie. One hundred and ten hard items. Both arms run in the same
pass, so the only difference is how many attempts are allowed and who decides.

| arm | rule | solved | rate |
|---|---|---|---|
| A | one greedy attempt | 13 | 0.1182 |
| B | up to three attempts, the task's own tests decide | 19 | 0.1727 |

Paired difference: **plus 5.45 points**, six discordant pairs in favour of B and **zero in favour of A**,
exact McNemar p = 0.0312. Ninety-two minutes, zero dollars.

**Verdict: passes the preregistered rule** of at least five points paired with a lower bound above zero. It is
the first positive result on our own bank, with our own model, under a rule written before the run.

What it means concretely: the selection step is free of regressions. Not one task that the single attempt solved
was lost by allowing two more attempts, which is what an execution check buys and what a vote or a self-judge
does not. The cost is up to three times the compute for 5.45 points.

**Caveats, stated now rather than later.** The absolute numbers are low, and the effect is small enough that it
needs a second sample of tasks to be sure: the bank has 110 hard items and they were all used here, so a genuine
fresh-band confirmation requires new hard items, not a rerun of these. Two extensions are worth running before
the number is treated as settled: a repeat with different sampling seeds on the same items, and a hard-band
growth pass so there is an unseen block to confirm on.

**What changes in practice.** Nothing in the code: the local harness already defaults to three samples with
execution gating. What changes is the status of that default. It was a design choice inherited from prior art;
it is now a measured gain on our own tasks with a paired test behind it, and it stays on.

## P-015 stage one: the free shakedown (30 November 2026)

**Question.** Does the harvest, conversion and training pipeline work end to end at zero cash, and what
yield does a local teacher actually produce?

**Run.** `tools/harvest.py`, Wright on Charlie (`Qwen/Qwen3-4B-Instruct-2507`, 4-bit), the full 110-item
`bank-hard` band, 3 samples per task, `$0.00`.

| quantity | value |
|---|---|
| tasks | 110 |
| attempts | 330 |
| traces kept (passed the task's own tests) | 45 |
| attempts rejected | 285 |
| yield per attempt | 0.136 |
| wall clock | 92.6 min |
| attempts per minute | 3.6 |

Conversion (`tools/traces_to_sft.py`, eval fraction 0.15, cap 2 per task): 45 in, 29 records out, 19 distinct
tasks, 12 dropped as exact duplicates, 4 dropped by the cap, 0 holdout leaks. Train 24 records, eval 5.

**What this establishes.** The pipeline is real: harvesting is resumable, the converter dedupes and splits
by task, and the record count is reproducible from the trace file. That was the point of the shakedown.

**What it kills.** The assumption behind P-015 stage two was that a corpus could be grown by harvesting
Wright himself. At 13.6 per cent yield and 3.6 attempts a minute, 20,000 traces would need about 147,000
attempts and 680 hours on Charlie. The local teacher cannot build its own corpus at any useful scale, and
27 per cent of what it does produce is a duplicate of something already kept.

**Consequence for the paid run.** The teacher must be stronger than the student on the tasks being
harvested, and the task pool must be wider than the hard band. Two changes, both cheap: harvest the
529-item easy band and the middle of the distribution where a 4B already succeeds most of the time, and
use DeepSeek Flash as the teacher on hard items where the local model stalls. The measured cost per kept
trace, not per call, is the number to plan against from here.

**Status.** Infrastructure PASS. Capability claim: none. No adapter has been trained on 29 records and none
will be scored as a result.

## P-017 wide easy-band harvest, 30 November 2026

Preregistered at 41a876b before the first trace. 544 tasks from families/bank-easy, 2 samples per task,
execution-gated, local Qwen3-4B-Instruct-2507 at 4-bit.

| quantity | value |
|---|---|
| tasks | 544 |
| traces kept | 860 |
| attempts rejected | 228 |
| yield per attempt | 0.79 |
| wall clock | 226.4 min |
| attempts per minute | 2.4 |

Conversion with families/bank-hard held out: 632 records over 432 tasks, train 566, eval 66, 216 duplicate
codes dropped, 12 holdout drops, 0 cap drops.

Contrast with P-015 on the hard band: 0.136 yield at 3.6 attempts per minute. The easy band supplies at 5.8
times the rate per attempt. Supply has to be sampled near the model's competence until the teacher changes,
which is what P-015 concluded and P-017 now measures at scale.
