# Bank defect: 11 of 110 hard items were unsolvable

**Found:** 1 December 2026, while diagnosing why DeepSeek failed an item a correct solution should pass.
**Fixed:** commit `fa465d3`, tool `tools/fix_bank_names.py`, verified on mbpp_6.

## What was wrong

Each task has an `entry` name and the test file imports it. But for 11 items the assertions called a
different function entirely, because the assertion bodies were carried over from the original MBPP task
under its own name.

Example, mbpp_6: the spec says define `is_Power_Of_Two`, the import line imports `is_Power_Of_Two` and
the assertions call `differ_At_One_Bit_Pos`. A model that follows the spec to the letter gets a NameError.
No amount of harness, samples or repairs could pass those items. They were unwinnable by construction.

The eleven: mbpp_6, 18, 56, 70, 164, 580, 592, 630, 735, 751, 797.

## Why this matters to every number we have

- The hard bank's true ceiling was 99 of 110, not 110. Every pass rate is divided by a denominator that
  includes eleven impossible items.
- The twenty-item development slice contained five of them: mbpp_6, 18, 56, 70 and 164. A quarter of that
  slice was unwinnable, so the maximum attainable score on it was 15 of 20 and every flat result between
  a control and a treatment was being measured against a target with a hole in it.
- Restated on solvable items only: 4B greedy 13 of 99 is 0.1313 rather than 0.1182 and k8 selection at 22
  of 99 is 0.2222 rather than 0.2000. These are restatements of old runs, not new measurements.

## What is not yet known

Whether any of the eleven would actually have been solved. Restating the denominator assumes the old
solutions were correct, which is exactly the thing that could not be tested. The only honest way to know
is to rerun the baseline on the fixed bank.

## Consequences

1. Rerun the 4B baseline on the fixed bank before any further harness comparison.
2. Rerun k8 selection, because its 22 passes were counted against the broken denominator.
3. Every prior decision note that quotes a rate now carries a footnote and the restated figures above
   are the ones to quote until a fresh run replaces them.
4. Add a bank gate: no family ships until every assertion's callee matches its entry name. This should
   have been caught by `bank_gate.py` and was not.
