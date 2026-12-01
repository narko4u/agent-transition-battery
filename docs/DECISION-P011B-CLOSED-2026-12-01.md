# P-011b closed: the 27B probe never ran

**Closed:** 1 December 2026, after four attempts and zero scored items.

## What happened

| Version | Outcome | Cause |
|---|---|---|
| 1 | failed at 33 min | output directory captured the 57MB llama.cpp tree, build never completed cleanly |
| 2 | failed | `cannot find -lCUDA::cuda_driver` |
| 3 | failed | same link error after symlinking the driver stub; Kaggle exposes no CUDA driver target |
| 4 | failed after roughly two hours | `cannot find -lcuda` after the source patch, because no stub library exists in the image |

The model itself was never the problem. The packing loads and answers correctly on Charlie, verified with a local
llama-server that returned a correct fenced function at `finish: stop`. What failed four times is building
llama.cpp with CUDA inside a Kaggle session whose toolkit has no driver library.

## Decision

The substrate lane is closed. No fifth attempt. The timebox was set before version 3 and it has been honoured.

Two reasons this costs us little. Eddie has already decided the 4B is the permanent seat, so the 27B could
only ever have produced a ceiling estimate. And there is now a cheaper way to get that same estimate.

## Replacement

The ceiling question is "is this bank solvable by a strong model under our harness". That does not require a
local 27B. The harness now has an API backend, so `deepseek-chat` runs the identical loop against all 110
hard items for cents, in minutes, with no build and no GPU. That run is the ceiling probe from here on.

## Limit carried forward

We still cannot say how a 27B ternary model performs on this bank. That is an open question, not a claim in
either direction and the honest record says so.
