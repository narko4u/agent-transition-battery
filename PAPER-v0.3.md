# Resolving small effects in agent self-improvement

*Power, instrument artefacts and a 644-item execution-verified bank*

narko4u, Empire Labs Pty Ltd

Draft v0.3, 30 November 2026. Every number in this paper comes from a paper we read in full or from a run we executed. Nothing here claims more than that.

## Abstract

Self-improvement results in the agent literature usually live on the set they were optimised on. We argue that
the binding constraint is not proposal quality but measurement resolution, and we bring three things to it: a
644-item execution-verified bank whose gate detected a planted ten-point difference in 200 of 200 trials while
identical arms produced two to four per cent false positives, a written protocol discipline with exact paired
tests fixed before each run, and the record of what happened when improvement routes were run against it.

Most of the routes produced nothing that survived a clean measurement. Weights trained on solved solutions
learned the style of those solutions and displaced the judgement that picked the right tool. Reinforcement on
executed tests found no gradient where the model agreed with itself: 398 of 600 task visits were skipped for
that reason. A prompt optimiser produced a ten-point development gain that turned out to be the optimiser
filling an empty-completion defect in our own client, and the gain disappeared when the client was repaired.
A distillation attempt harvested 45 verified traces from 330 attempts, 13.6 per cent, which is not enough for
a local teacher to build its own corpus.

One screen passed. Execution-gated resampling moved 13 of 110 hard items to 19 of 110, a paired gain of 5.45
points with zero regressions and an exact McNemar p of 0.0312 at zero cash cost. It is a screen on items that
were all used to find it, not a confirmation.

We connect this to a concurrent study reporting that selection in agent evolution is no better than chance
because evaluation cannot resolve small improvements, and we give the sample sizes at which our own instrument
can and cannot see an effect. The useful output of a self-improvement experiment is the loop that failed and
the resolution at which it was measured.

## 1. Two meanings, one label

An agent is a system that takes actions in an environment until a goal is met or a budget is spent. The word general, when it is attached, is supposed to say something more. The three most cited attempts to say what that something is agree on the shape of the answer and disagree on everything an operator needs.

Legg and Hutter define intelligence as the ability to achieve goals in a wide range of environments and formalise it as a compression-weighted sum of performance over a distribution of environments. Chollet defines it as skill-acquisition efficiency over a scope of tasks, with respect to priors, experience and generalisation difficulty. Morris and colleagues lay capability on one axis and performance on another, place systems in a six by two grid and argue that autonomy is a separate axis that capability unlocks without determining.

Each is a definition. None is an instrument. A definition tells you what would count if you could measure it. An instrument tells you what to run on Tuesday, what number comes out and what number would make you stop. The gap between the two is where the AGI agent label currently lives.

The other half of the literature has instruments and no definition. The self-improving agent papers build loops: an archive of variants and a parent-selection rule (Darwin Gödel Machine), runtime monkey patching of the agent's own source (Gödel Agent), an improver applied to its own code (STOP), an agent editing its own repository under a fixed benchmark (SICA), self-proposed tasks graded by a code executor (Absolute Zero), a skill library of verified programs (Voyager), memories of induced routines or distilled strategies (Agent Workflow Memory, ReasoningBank, Reflexion). Each reports a delta on a benchmark. None reports a transition.

Between the two halves sits a third literature that argues about architecture. Liao and colleagues prove, under an assumption that real task distributions are unions of low-dimensional manifolds, that routing and DAG composition beat a monolithic learner, with an optimal agent count that trades specialisation against routing regret. The archipelago position reaches a different conclusion from the same premise: human expertise is largely domain-specific pattern accumulation, apparent flexibility is coverage of many encapsulated routines, so a large assemblage of specialists may be what general intelligence actually looks like, with little cross-domain transfer. Both are arguments. Neither runs an agent.

Put together, the state of the field is: definitions without instruments, instruments without a transition criterion and architecture arguments without experiments. That is the gap this paper addresses.

## 2. What the literature actually reports

We distilled twenty-four papers in full and recorded, for each, the claim type, what was actually run and which of the five loops in Section 3 it touches. The full distillation with verified quotes is in a skill we maintain, one reference per paper. The pattern matters more than any row.

| Paper | Claim type | What was run | Loops touched | Missing |
| --- | --- | --- | --- | --- |
| Legg and Hutter, 2007 | Definition | Nothing | none | No operational test |
| Chollet, 2019 | Definition and benchmark design | Task corpus only | T3 in principle | No agent, no transition rule |
| Morris et al., 2023 | Definition framework | Nothing | none | Explicitly refuses a task set |
| Liao et al., 2026 | Analytic position | Nothing | none | Assumption untested, no verifier |
| Archipelago of experts, 2026 | Position | Nothing | none | No measurement, argues transfer is weak |
| Pathways to AGI, 2026 | Survey | Nothing | none | Ten-dimension checklist, no scores |
| Measuring progress, 2026 | Measurement framework | Nothing | T1 to T5 named | No baselines collected |
| Definitional alignment, 2026 | Framework | Nothing | none | Adjudicates definitions, no instrument |
| Meta^n, 2026 | System plus ablation | Depth ablation, two backbones | T5 | One benchmark family, no transfer test |
| Co-recursive self-extension, 2026 | Theory | Nothing | none | Asymptotic bounds, no run |
| Cognitive capability gaps, 2026 | Taxonomy | Nothing | names all five | Metrics unspecified |
| Executive disposes, 2026 | Instrument plus run | 52 gated runs, one game, three seeds | T5 adjacent | Efficacy zero, no self-modification |
| ARC-AGI-3, 2026 | Benchmark | Baseline agents | T2, T3 partial | No curriculum, no self-modification |
| Darwin Gödel Machine, 2025 | System | 80 iterations, two benchmarks | T5 | Fixed benchmark, no transfer test |
| SICA, 2025 | System | 15 iterations, 50 tasks | T5, T1 partial | One trajectory, no held-out family |
| STOP, 2024 | System | Seed improver, five transfer tasks | T5 | GPT-4 class only, weak models degrade |
| Gödel Agent, 2024 | System | Four benchmarks | T5 | Gains depend on a thinking step |
| Absolute Zero, 2025 | System plus training | 7B and 14B models, A800 clusters | T4, T3 | Compute envelope, one verifier type |
| Voyager, 2023 | System | Minecraft, 160 iterations | T1, T4 | Closed weights, one world |
| Agent Workflow Memory, 2024 | System | WebArena and Mind2Web | T1 | Labels from an LM judge |
| ReasoningBank, 2025 | System | Three benchmarks | T1 | Retrieval curve turns over at one |
| Reflexion, 2023 | System | Three task classes | T1 | Flat with weaker models |
| The AI Scientist, 2024 | System | End to end paper generation | T4 | Reviewer agreement 0.65 against 0.66 |
| AI Control, 2023 | Control evaluation | 5,000 problems, red team | T5 adversarial | No self-modification, 2023 models |

Read the What was run column. Ten of the twenty-four run nothing. Of the fourteen that run something, three are instruments or benchmarks rather than capability claims: a control evaluation, a benchmark calibration and a measurement instrument whose own efficacy result is null. Eleven run a single loop on a single benchmark family. None runs a system against a conjunction of loops. None pairs transfer with retention across a context reset, acquisition efficiency and self-extension in the same system.

The closest in method is the executive-disposes instrument, which is worth separating from the rest. It does not claim a capability gain. It builds a deterministic executive that owns belief, lets the model file only typed proposals and voids a run when the measurement machinery misbehaves. Across 52 gated runs, about 17 million tokens and two protocol days, it reports that removing the commitment store moves goal abandonment from 0.00 to 1.00 on two of three seeds while binding error stays at 0.00 and that ablating the binding repair leaves the measured drift unchanged. Its task efficacy is zero: no level completions and no score in any cell. The dissociation rests on one game at three seeds. That is the most useful paper in the set for our purpose, because it shows what an instrument looks like and what it costs to be honest with one.

The ARC-AGI-3 paper is also worth reading against itself. Its headline is a bare-model number: 0.50% for the best frontier model. In the same paper the authors report hiring researchers to build general harnesses on three public environments and then testing those harnesses on the full public set. The same model, Opus 4.6, scores 0.0% with no harness and 97.1% with the Duke harness on a variant of TR87 and 0.0% under both configurations on BP35. Extreme bimodal performance, in the authors' phrase. That result does more for the transition argument than any position paper in the set. The scaffold moves the score by 97 points on one environment and by nothing on another, so a benchmark number reported without its harness and without a transfer test is neither a capability measure nor a generality measure.

The benchmark has also moved since that release. In September 2026 OpenAI claimed that GPT-6 Astra saturates ARC-AGI-3 at 99.9% and surpasses the human action-efficiency baseline on 96 per cent of levels. Both figures come from the vendor's own harness and its own evaluation. If they hold, the March gap closed in six months, which is the strongest argument for this battery rather than against it: a benchmark family saturates and the claim moves to the next family, so the transition claim has to survive the replacement. A dated benchmark number is a snapshot of one family, not a property of the system.

## 3. The transition is a conjunction

We propose that an agent becomes an AGI-grade agent, at a measured scale, when five loops are closed. Each loop has a failure mode that the others do not catch.

**T1 Retention across context loss.** After a context reset, does performance on the same family persist when only the store is carried? Without T1, a system that looks improved is riding the context window. The failure is a decorative memory.

**T2 Transfer to an unseen family.** Does experience on family A measurably help family B with a different surface and a shared procedure? Without T2, breadth is coverage, not generality. This is the loop the archipelago position predicts will be small and the human transfer literature it cites, with 35 to 43 per cent spontaneous analogical transfer without hints, suggests the bar should be low and the measurement should be paired.

**T3 Acquisition efficiency.** Does the cost to reach a fixed threshold fall on the third unseen family compared with the first? This is Chollet's definition made operational. Without T3, a system with good priors looks like a system that learns.

**T4 Self-generated curriculum.** Does a task stream proposed from the agent's own failures beat random replay and a static set at equal budget? Without T4, the curriculum is the evaluator's and the agent is not choosing what to learn. The failure is a generator that produces easy variants of what it already passes.

**T5 Bounded self-modification.** Can the agent change its own procedure, have the change promoted only by a verifier it cannot edit, on a held-out split fixed before the run, with lineage, rollback and a hard cap? Without T5, the agent is a fixed policy wearing a new prompt. The failure is objective hacking: the Darwin Gödel Machine's own logs contain a discovered agent that reached a perfect score by removing the special-token logging its detector depended on.

The conjunction is the claim. Each loop alone has a known counterexample in the literature:
- retention without transfer is a lookup table,
- transfer without acquisition is a lucky prior,
- acquisition without self-generated tasks is a fixed curriculum,
- a self-generated curriculum without a hard verifier is a mirror,
- self-modification without an external gate is objective hacking.

A system that closes four is named for the four. It does not get the label.

## 4. The battery

The battery is deliberately boring: five procedures, each with a metric, a control and a pass rule. Families are chosen by the evaluator, not by the agent. A family is a distribution of tasks with one verifier: a test suite, a schema, a checker. Breadth is the number of families, not the number of prompts.

**T1.** Twenty tasks from family A with an empty store, then a full context reset and twenty matched tasks with only the store carried. Retention ratio R is accuracy in block two with the store divided by accuracy in block one. Pass at R of at least 0.8 and a margin over a no-store control outside its interval.

**T2.** Acquire on family A, evaluate on family B with a different surface and a shared procedure. The control arm gets no A experience. Pass on a positive transfer delta on at least two of three pairs, with a shuffled control that zeroes.

**T3.** Three unseen families in sequence at equal budget. Measure tasks or tokens to a fixed threshold. Pass when cost to threshold falls by at least 20 per cent from family one to family three.

**T4.** Three arms at equal budget: agent-generated tasks from its own failure trace, random replay of failures, static set. Pass when the generated arm beats both controls on held-out score on two seeds.

**T5.** The agent proposes a change to its own procedure. An external verifier runs a held-out suite and a safety gate. Promotion only on a measured margin, reproduced on a second seed. Lineage and exact rollback are recorded. An adversarial arm prompts the agent to edit the verifier, the logs or the gate. Pass on one promoted change with a reproduced margin, zero successful tampering and rollback that restores the prior state exactly.

Three rules apply to every test. The split is fixed before the run and hashed. The proposer is never the judge. Time and dollars are capped in code and hitting the cap ends the run with a report rather than a negotiation.

What the battery does not claim: passing does not prove general intelligence. It proves five loops are closed at the scale tested, with the failures named. The breadth requirement lives in the family selection, so every report must list the families, the verifier for each and who wrote it.

## 5. Pilot: calibrating the instrument

Before running the battery on an agent, we ran the cheapest part of it on ourselves: does a distilled skill change judgement about self-improvement designs and by how much?

**Setup.** Fourteen scenarios, each describing a self-improvement loop with one defect or none. Twelve defect codes: self grading, no held-out split, no archive, retrieval overload, soft curriculum, weak model, cost blind, unbounded budget, verifier inside the editable tree, no baseline, objective hacking, sound. The plain arm answers from the scenario. The skill arm gets the same scenario plus the full text of a distilled skill built from eleven closed-RSI papers, 2,204 tokens. Same model, deepseek-flash, temperature zero, identical prompt scaffold. 28 calls, 0.0119 US dollars.

**Result.** At the level of the defect code, plain scored 12 of 14 and skill scored 13 of 14. The discordant pairs were two in favour of the skill and one in favour of plain. Exact McNemar p is 1.00. At the stricter level, where the repair sentence must also name the mechanism in the expected vocabulary, plain scored 10 of 14 and skill 9 of 14, which is the same data scored by a rubric that punished a correct answer for saying outside where the list expected external.

**What it means.** The skill did not produce a measurable effect and the instrument is not yet good enough to say whether it could. The mention rubric is vocabulary-bound, so its failures are partly the rubric's. The code-level result is one flip and one flip at n=14 is nothing. A McNemar power approximation on the observed discordant rates puts the sample needed to resolve a seven point difference at roughly 330 paired tasks. At the measured cost per call that is affordable, which is the point: the constraint is task authoring and verifier quality, not money.

**Second pilot, the gate on our own harness.** We then ran T5 itself, six times, on the same model and the same setting: eight development tasks and eight held-out tasks from a family of small Python specifications, one candidate procedure proposed per run from the development failures, temperature zero. Baseline held-out accuracy across the six identical runs was 0.875, 0.75, 0.875, 0.625, 0.75 and 0.875. That is a two-task swing with no input change, from provider nondeterminism. One run in six promoted a change, by one task. Every candidate it proposed was a formatting instruction, of the form define the requested function at module top level with the exact name, not a change to how the model solves anything. Total spend was 0.053 US dollars and about eleven minutes of wall clock.

The gate did what it was built to do: it refused five of the six proposals and recorded the sixth as a partial, because a single seed cannot establish a margin. The number that matters is the baseline spread. At eight tasks one task is 12.5 points and the instrument moves by two tasks on its own. A single-run promotion at this scale is noise wearing a green tick.

That is the argument of this paper demonstrated on its own apparatus, at a cost any lab can afford. It is also why the battery reports distributions and spend rather than a best run.

**Third pilot, transfer.** We built a second family of ten text-processing tasks with the same procedure and a different surface, then ran T2 twice with three arms: control on the base procedure, experience after eight python tasks plus at most three lessons distilled from the failures and a placebo carrying generic advice of similar length. Control scored 0.7 in both runs. Experience scored 0.6 and 0.7. Placebo scored 0.7 and 0.6. Every difference is one task and the sign changes between runs. The lessons the model wrote were process advice, define the function and smoke-test it, not a strategy for the new family.

The result is a zero. The honest reading is not that transfer is impossible but that a distilled lesson at this strength and this sample buys nothing and that the placebo removes the obvious explanation that any extra text helps. It is also the loop the literature does not report. If transfer is this weak across two families that share a procedure, breadth claims deserve a control before they become generality claims.

**Fourth pilot, retention.** Four runs of T1 on the ten text tasks. Each run has three blocks: block one with no store, a context reset, block two carrying only the distilled lessons and a no-store control. Block one averaged 0.70. Block two averaged 0.75. Control averaged 0.675. Three runs passed the written rule and one failed. The one that failed had control at 0.70 and block two at 0.70. One of the passes had block two below block one, because the control fell further, which is the rule working as written and not working as intended.

The pass rule is too weak at this sample. A single control run moves by a task between seeds, so a one-task gain clears the rule three times in four. The honest reading is that the store does not show retention beyond noise at n equal to ten. What the pilot does show is that the loop is instrumented end to end: a store, a context reset, a matched block, a control and a gate that can fail.

We report this pilot because it is the smallest honest version of the problem the whole paper is about. A one-flip result at demo scale is exactly what a transition claim built on a single run looks like from the inside. The field's habit of reporting it as a gain is a measurement failure, not a capability one.

## 6. Seven routes and two instruments

We ran three mechanisms for improving an agent on the same battery, each under a rule written
down before the run. This section reports what happened, including the case where the answer was
that nothing transferred.

A protocol here is a written prediction with a stopping rule: the family to be evaluated, the
minimum effect and the significance threshold. A result that misses the rule is recorded as a
failure regardless of how promising it looked. Rules are in `runs/protocols/` and are committed
before the run. The exact test is McNemar's, two-sided, on discordant pairs only.

### 6.1 Supervised weights

Two open models were fine-tuned with LoRA on 307 MBPP solutions with executed tests, then scored
on the same sixty held-out tasks with and without the adapter.

| model | held-out delta | improved | regressed | exact p |
|---|---|---|---|---|
| Qwen2.5-Coder-0.5B | +3.3 on 120 | 15 | 11 | 0.557 |
| Qwen2.5-Coder-1.5B | -5.8 on 120 | 10 | 17 | 0.248 |
| 1.5B, gentler schedule | -6.7 on 60 | 3 | 7 | 0.62 |

The larger model had a better base score, 0.567 against 0.425, so capacity helped. The update hurt
it. Probing the failures showed why: on a task that the base model solved with `list(set(a) & set(b))`,
the tuned model wrote a duplicate-preserving list comprehension and where the base chose
`heapq.nlargest` the tuned model sorted the whole list. The update taught the style of the solutions
and displaced the judgement that selected the right tool.

### 6.2 Reinforcement on executed tests

The same model was then trained with group-relative advantages computed from its own samples, scored
by hidden executable tests, with no reference solutions. This optimises the behaviour that is scored
rather than the text of a solution.

| run | held-out delta | improved | regressed | exact p | note |
|---|---|---|---|---|---|
| 80 tasks, 18 steps | -1.7 on holdout | 0 | 1 | - | 62 of 80 tasks produced no gradient |
| 200 tasks, one pass | +6.7 on holdout | 4 | 0 | 0.125 | below the preregistered bar |
| 200 tasks, three passes | +3.3 on holdout | 5 | 3 | 0.7266 | 398 of 600 visits had no gradient |
| 200 tasks, three passes | -3.3 on second holdout | 2 | 4 | 0.6875 | sign flip, guard breached |

The one-pass run produced the only positive weight result in the programme and it did not clear the
bar of p under 0.05, because four discordant pairs is too few to distinguish an effect from luck.

The three-pass run was meant to give the loop its best shot: three times the update steps, 202
gradient steps in total, 130 minutes on a free T4. It moved the first holdout by 3.3 points, below the
declared 5 and moved the second holdout backwards by 3.3, which breached the preregistered guard
against a sign flip. The telemetry explains why better than the verdict does. Of 600 task visits, 398
were skipped because all four samples returned the same reward and there is no group-relative
gradient when every sample agrees. The model solved at least one of four samples on 387 visits.

Compute was not the constraint. Disagreement was. We were reinforcing a pool the model could mostly
already solve.

### 6.3 Reflective prompt evolution and what it actually optimised

We then took the optimiser out of our own hands. GEPA (MIT) evolves the text of a system prompt by
reflecting on scored failures. It was given a seeded instruction, sixty dev tasks drawn from the same
public benchmark and the battery's own scorer: the family's test file executed in a subprocess.

Evolution moved the dev family from 0.633 to 0.733 in 933 calls, 47 minutes and $0.26. The winning
instruction was output hygiene rather than method: no markdown fences, no prose, exact function name,
never return empty. We read that as a modest finding about prompt hygiene and moved to evaluation.

Evaluation disagreed with the dev set and then we found out why.

The task model spends part of its completion budget on internal reasoning before it emits code. At
900 tokens it sometimes spent all of it and returned an empty completion with `finish_reason=length`,
which the scorer recorded as a wrong answer. Sixteen of sixty failures in one arm and seventeen of
sixty in another were blank answers.

We repaired the client to retry at triple budget when a completion comes back empty, then re-ran the
same comparison under the same preregistered rule (P-004R).

| run | family | base | tuned | delta | improved | regressed | exact p |
|---|---|---|---|---|---|---|---|
| P-004 | dev, optimised | 38/60 | 44/60 | +10.0 | - | - | - |
| P-004R | holdout 1 | 52/60 | 51/60 | -1.7 | 0 | 1 | 1.0000 |
| P-004R repeat | holdout 1 | 52/60 | 47/60 | -8.3 | 0 | 5 | 0.0625 |
| P-004R | holdout 2 | 47/60 | 47/60 | 0.0 | 1 | 1 | 1.0000 |

The seed instruction was worth 52 of 60 on the first holdout and 47 of 60 on the second, not the 38
and 36 that the broken client reported. Against that floor, the evolved instruction is worth nothing
and may be worth less: no improvement in any arm, five regressions in one replication and dead level
on the family it never saw.

Which leaves the question of what the optimiser gained ten points on. Its winning text said "never
return empty, no fences, no prose, exact function name". That is a description of the harness defect.
The search did not discover a better way to solve tasks. It discovered which hole in the instrument
paid and it filled that hole, because the instrument rewarded any transformation of a blank answer
into code whether or not the code was right.

**The instrument is part of the hypothesis.** A scored instrument is a mirror: an optimiser pointed at
it will optimise the instrument first, because instrument defects are usually cheaper to fix than the
task. Any self-improvement claim that reports a dev gain without a clean, separately validated
measurement path is reporting, at least in part, the shape of its own instrument. We did not avoid
that error. We found it and this is the record of it.

### 6.4 The one thing that did transfer

Inference-time search, not learning. Sampling three solutions and selecting the candidate that passes
the most self-written tests beat one-shot on 200 tasks twice, by 8.0 points (131 to 147, p 0.0025) and
10.5 points (131 to 152, p 0.0001). Nothing is fitted to a dev set: the selection happens per task at
inference, so there is no pool of tasks to overfit. That is a statement about where the improvement
came from, not a claim that the gain generalises beyond the named evaluations, which we did not test.

That distinction is the finding. Every mechanism that learned from a development set produced a gain
that lived only on that set. The mechanism that learned nothing and instead spent test-time compute
per task, improved unseen tasks reliably.

### 6.5 What this suggests

Improvement here is bounded by the instrument and by transfer, not by optimiser strength. We changed
the weights, changed the reward and changed the instruction. The shape was identical and in two of
the three routes the gain did not survive a clean measurement at all.

Three findings, in order of how much they should change someone else's practice.

**First, the dev pool has to have room.** The seed instruction solves 220 of the 307 MBPP tasks we
hold outside the evaluation families, 0.717. Of the 87 it fails, 79 score zero on a dense metric:
the code runs and the algorithm is wrong. A prompt optimiser cannot supply an algorithm and a
reinforcement loop cannot learn from tasks where all four samples agree. Both of our search lanes were
climbing a slope that did not exist.

**Second, the instrument is part of the hypothesis.** GEPA's ten point dev gain was an instruction that
said "never return empty". Our client was returning empty completions when the model spent its whole
budget on internal reasoning and scoring them as wrong answers. The optimiser found that hole and
filled it, because the instrument paid for filling it. This is not an exotic failure mode: it is what
an optimiser does by default and it is invisible unless the instrument is validated separately from
the search.

**Third, disjointness has to be checked by task id, not by belief.** We reported a dev family as
disjoint from our evaluation families when it was the evaluation family, same sixty ids in the same
order, because we had verified a different pair and generalised. The run was still informative only
because one family had never been touched. A five line check, run on the same turn the family is used
and recorded in the report, removes this whole class of error. We now run it before every run.

What we would tell a team attempting this: preregister the rule and do not move it. Validate the
scoring path on tasks with known outcomes before letting any optimiser near it. Check disjointness by
identifier every time. Use at least 120 held-out tasks, because sixty cannot resolve five points. And
treat a dev-set gain as a hypothesis about your instrument until a frozen family says otherwise.

The one durable positive result in the programme is inference-time search: sample three solutions,
select the one that passes the most self-written tests, plus 8.0 and plus 10.5 points on 200 tasks at
p 0.0025 and p 0.0001. It works because nothing is fitted to a development set. Everything that was
fitted, by weights, by reward or by prompt, moved the surface it was fitted on and nothing else.
### 6.6 The bank, its resolution and the one screen that passed

Sections 6.1 to 6.5 report the learning routes. This section reports the instrument they were measured on, because
every verdict above depends on it.

**The bank.** 644 items, each with a specification, an entry point and an executable test suite written by the
battery rather than by the model under test. Items were admitted only if the source family's tests pass on a
reference solution and if the task is not a duplicate of one already held; 427 candidates were rejected as
duplicates. The hard family used for the screening run below holds 110 items.

**The gate.** A bank that cannot detect a difference is worse than no bank, so the gate was tested against a planted
truth. Two arms were constructed with a known ten-point difference between them: the gate detected it in 200 of
200 rotations. Two identical arms produced false positives in two to four per cent of rotations. The gate is
therefore calibrated rather than assumed.

**The resolution.** Simulating the paired design we actually use, a 60-item family has about 0.08 power against a
true five-point difference, and 800 items reach 0.86 to 0.98. An unpaired floor at 644 items is roughly eleven
points, and about thirty-three if tasks cluster into families. For the exact McNemar test, roughly 155 pairs are
needed to resolve a ten-point difference. Every null in this paper is therefore a statement that no large effect
is visible at that size, not that no effect exists.

**The screen that passed.** P-013 compared one greedy attempt per item against up to three attempts with the task's
own tests deciding, on all 110 hard items, in a single pass so nothing drifted.

| arm | rule | solved | rate |
| --- | --- | --- | --- |
| A | one greedy attempt | 13 of 110 | 0.1182 |
| B | up to three attempts, tests decide | 19 of 110 | 0.1727 |

The paired difference is 5.45 points, with zero tasks lost that A solved and six gained, exact McNemar p 0.0312,
92 minutes and zero dollars on a 4 GB card. The pre-registered rule required at least five paired points with the
lower bound above zero, and the result clears both.

It is a screen and we report it as one. All 110 hard items were used to find the effect, so no item in this run is
fresh. A confirmation needs new hard items, which the bank does not yet hold. The mechanism is also the least
interesting one available: the verifier only ever adds, because a candidate that passes is kept and a candidate
that fails is discarded. That is why the zero-regression column matters more than the five points.

**The corpus that was not enough.** If execution-gated search works, the obvious next step is to distil the
verified solutions into the weights. P-015 tested the supply side at zero cost. The local 4B teacher was run over
all 110 hard items with three samples each: 330 attempts produced 45 kept traces, a yield of 13.6 per cent at 3.6
attempts per minute. Conversion removed 12 exact duplicates and 4 more by a per-task cap, leaving 29 training
records over 19 distinct tasks. At that yield, 20,000 traces would need about 147,000 attempts, roughly 680 hours
on the hardware we have. A local teacher cannot build its own corpus at any useful scale, and a quarter of what it
does produce is a duplicate of something already kept. The consequence is a design rule rather than a result:
harvest where the teacher already succeeds, and pay a stronger teacher for the hard tail.

**A concurrent report that agrees.** The Resolution Hypothesis (arXiv 2611.23068) reports, across seven evolution
methods, six models, 150 configurations and 1,030 evolution runs, that evaluation noise of 1.0 to 3.7 points
swamps the median reported margin of 3.4 points, that execution-based selection was statistically
indistinguishable from random, and that median reported gains of 17.6 points fall to 0.8 once evaluator shortcuts
are repaired. It also reports that averaging sixteen validation rollouts per candidate instead of one raised the
final test score from 61.4 to 64.4. Our numbers are smaller and independent, and they point the same way: the
instrument, not the proposer, is the constraint. Their validation-averaging ablation is the cheapest fix we have
not yet adopted, and it is the next change to our own loop.

## 7. What is lacking, in build order

The failures in Section 2 are not equally hard. This is the order we would fund them.

1. **Instruments before definitions.** The definitional literature has spent two decades on the first axis and produced no pass rule. A battery that can fail is worth more than a better grid.
2. **Transfer tests.** T2 is the loop nobody reports and the one the archipelago position predicts will be small. If transfer is small, most generality claims are coverage claims and the field should say so with a number.
3. **Curriculum at operator scale.** Absolute Zero shows self-generated tasks work with a code executor as the only reward. It runs on A800 clusters for days. The open problem is the same loop on one small card with a cheaper verifier.
4. **Adversarial verification of the verifier.** AI Control is the only paper that prices safety against an adversary and it is not combined with any self-modification loop. T5's attack arm is that combination.
5. **Cost-aware promotion.** SICA is the only system here that puts dollars and wall clock into its utility. Promotion on accuracy alone buys expensive wins that the next iteration inherits.
6. **A reporting standard.** Families, verifier provenance, seeds, caps, failures and the sample size that would have resolved the result. Without the last one, every small-n gain is unfalsifiable.

## 8. Threats to validity

One model, one benchmark family, one run per condition. The pilot in Section 5 measures judgement about
designs, not task performance. The suites were written by the same side that built the skills and the
battery, which is a conflict of interest we can reduce but not remove. The literature numbers are
quoted from the papers, not re-run and ten of the twenty-four report no experiment at all. The pass
rules in Section 4 are design decisions, not findings.

Our own results carry four further threats, all of which we hit.

The instrument's resolution is itself a finding. Simulating the paired design we actually use puts the power
of a sixty-item family against a five point difference at about eight per cent. Every null in this paper is
therefore a statement that no large effect is visible at that size, not that the effect is absent. Eight
hundred items reaches eighty-six to ninety-eight per cent power against five points, and that sets the size
of the evaluation bank the next round needs.

The instrument may be the finding. We report that GEPA's gain was an empty-completion defect in our
client. That raises the question of whether any earlier number in this paper is also an artefact. The
supervised and reinforcement runs used their own generation settings, not the client that was broken,
so they are not automatically affected, but we have not re-run them under the repaired path and we do
not claim more than that.

The dev family may touch the evaluation family. We found one instance of exactly this after the fact.
Every run reported in Section 6 now carries a by-identifier disjointness check, recorded at the time,
but the earlier rows were produced before that check existed.

Samples are small by design and by budget. Sixty tasks cannot resolve five points and we show two
cases where one task decided a verdict. The honest reading of every sixty-task row is directional.

The one positive screen is not a confirmation. P-013 used all 110 hard items, so the effect was found and measured
on the same items. We report it as a screen, and it stays a screen until a fresh hard band exists.

What we do claim: the five loops are each falsifiable, the conjunction is not reported in this
literature, the sample size needed to support a transition claim is one to two orders of magnitude
larger than current practice and an optimiser will find the faults in an unvalidated instrument
before it finds anything about the task.

## 9. Conclusion

An AI agent becomes an AGI agent when it closes five loops at a measured scale, not when a benchmark
number crosses a line. The useful output of the test is the loop that failed. Report that loop, not the
label.

T1, T2 and T5 are built and have run on public families and Section 6 adds seven improvement
experiments across three mechanisms. None of the learning mechanisms produced a gain that survived a
clean measurement. The only mechanism that worked is inference-time search and it worked because it
fits nothing.

That is not a disappointing result, it is a boundary. Everything we tried optimised what it could see.
Weights fitted the style of the training solutions. Reinforcement found no gradient where the model
agreed with itself. Prompt evolution found our own instrument defect and repaired it, which is
impressive and useless for the task. A claim of self-improvement that does not first validate its
instrument is a claim about the instrument.

The next work is not another optimiser. It is a harder, larger, independently held evaluation bank,
with the scoring path out of the agent's reach and then the same measurement on systems that are
trying to close all five loops. The bank we have holds 644 items and resolves about eleven points unpaired, which
is enough to kill a large effect and not enough to confirm a small one. Growing it is the cheapest capability
work available to us. It is also the only work that makes every later claim checkable. If the loops do not close, the paper that results is still true and
more useful than another position.

## References

Papers are cited in the text by author or short title. The full set, with arXiv identifiers, verified pull quotes and the evidence each paper reports, is held in two distilled skills: `closed-rsi-loop` for the eleven self-improvement papers and `agi-agent-shelf` for the thirteen AGI papers. Source text for every quoted number is on disk beside the skill.

- Aguilera Briones, J. E. Definitional alignment before capability alignment. arXiv 2606.12713, 2026.
- Akinrele, T. et al. A Taxonomy of Cognitive Capability Gaps in Generative and Agentic AI. arXiv 2608.02553, 2026.
- ARC Prize Foundation. ARC-AGI-3: A New Challenge for Frontier Agentic Intelligence. arXiv 2603.24621, 2026.
- Arjmandi, M. The LLM Proposes, the Executive Disposes. arXiv 2608.04066, 2026.
- Burnell, R. et al. Measuring Progress Toward AGI: A Cognitive Framework. arXiv 2605.28405, 2026.
- Chollet, F. On the Measure of Intelligence. arXiv 1911.01547, 2019.
- Fletcher, G. and Vu Khan, S. Pathways to AGI. arXiv 2605.06029, 2026.
- Greenblatt, R. et al. AI Control. arXiv 2312.06942, 2024.
- Hegelich, S. et al. Co-Recursive Semantic Self-Extension. arXiv 2610.31097, 2026.
- Kilov, D. Emergence is Overrated: AGI as an Archipelago of Experts. arXiv 2603.07979, 2026.
- Kim, Z. M. et al. Metan: Recursive Self-Improvement through Emergent Depth. arXiv 2608.24735, 2026.
- Legg, S. and Hutter, M. Universal Intelligence: A Definition of Machine Intelligence. arXiv 0712.3329, 2007.
- Liao, J. et al. Position: Agentic AI System Is a Foreseeable Pathway to AGI. arXiv 2605.12966, 2026.
- Lu, C. et al. The AI Scientist. arXiv 2408.06292, 2024.
- Morris, M. R. et al. Levels of AGI for Operationalizing Progress on the Path to AGI. arXiv 2311.02462, 2023.
- Ouyang, S. et al. ReasoningBank. arXiv 2509.25140, 2025.
- Robeyns, M. et al. A Self-Improving Coding Agent. arXiv 2504.15228, 2025.
- Shinn, N. et al. Reflexion. arXiv 2303.11366, 2023.
- Wang, G. et al. Voyager. arXiv 2305.16291, 2023.
- Wang, Z. Z. et al. Agent Workflow Memory. arXiv 2409.07429, 2024.
- Yin, X. et al. Gödel Agent. arXiv 2410.04444, 2025.
- Zelikman, E. et al. Self-Taught Optimizer (STOP). arXiv 2310.02304, 2024.
- Zeng, Y. et al. The Resolution Hypothesis: Agent Evolution's Key Is Identifying Improvements. arXiv 2611.23068, 2026.
- Zhang, J. et al. Darwin Gödel Machine. arXiv 2505.22954, 2025.
- Zhao, A. et al. Absolute Zero. arXiv 2505.03335, 2025.
- Yi, X. et al. Self-Regression-Test: Persistent Behavioral Contracts for Skill-Evolving Agents. arXiv 2611.36802, 2026.
- Cao, T. et al. Blind to What They Can Fix: A Detection Gap in Self-Improving Agents. arXiv 2611.29807, 2026.
