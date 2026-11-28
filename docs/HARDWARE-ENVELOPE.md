# Hardware envelope: what Charlie can actually train

Measured 2026-11-29 on Charlie, an RTX 2050 with 4096 MiB of VRAM under WSL2, using
`tools/vram_probe.py` with the real models rather than arithmetic.

## The Qwen3.8 line cannot run here

The Qwen3.8 series was released in August 2026. The open-weight lineup is:

| model | parameters | licence | 4-bit size | fits Charlie |
|---|---|---|---|---|
| Qwen3.8-2.4T-A95B | 2.45 trillion | other | not quantisable here | no |
| Qwen3.8-Flash-Next | 180 billion | other | not quantisable here | no |
| Qwen3.8-27B | 27.8 billion | apache-2.0 | 16.1 to 16.6 GB at Q4, 9.9 GB at Q2_K_XL, 7.6 GB at IQ2_XS | no |

There is no small model in the Qwen3.8 line. Twenty-seven billion is the floor and even the most
aggressive 2-bit quantisation is twice the card's VRAM, so it would run from system RAM at a rate
that cannot complete a sixty-task evaluation in a working day. On the free Colab T4, 16 GB of VRAM
against 16.6 GB of Q4 weights leaves nothing for a KV cache or activations.

## Where the actual ceiling is

Qwen3.5, the previous line, still ships small Apache-2.0 dense models at 0.8B, 2B, 4B and 9B.
Qwen3-4B-Instruct-2507 was already in the local cache, so it was tested directly.

| test | result |
|---|---|
| 4-bit load, nf4 double quant | 2.42 GiB of weights, 109 seconds |
| Trainable parameters after LoRA r16 | 11,796,480 of 2,217,606,656, 0.53 per cent |
| Forward and backward, 20 tokens, bf16 compute | CUDA driver error, device not ready |
| Forward and backward, 20 tokens, fp16 compute | works, peak 4.85 GiB, which is already over the card and paging to host RAM |
| Forward and backward, 320 tokens, fp16 compute | CUDA driver error, device not ready |

So 4B loads and can do a toy step, but it does not train at the sequence length the battery uses.
Charlie's practical training ceiling remains the 1.5B class we already used. Anything larger needs a
rented GPU or a paid Colab tier and the decision to spend there belongs to Eddie.

## What this means for the programme

A bigger model was not the thing standing between us and a result. The diagnosis from the same day is
that the instrument was: a dev pool the seed already solved 72 per cent of, a sixty-task family that
cannot resolve five points and an empty-completion defect that made an optimiser look productive.
Re-running the same experiments on a stronger model without fixing those would produce the same shape
and cost more.

If a 27B is wanted, it is an API or a rental:
- Alibaba Model Studio serves Qwen3.8-Max and Qwen3.8-Flash; no key is held here.
- Qwen3.8-27B weights are Apache-2.0, so a rented 24 GB or 48 GB card is enough at 4-bit. At the
  prices we last saw, a full 120-task evaluation is roughly an hour of rental.

## Local 4B inference works and it is not an upgrade

Measured 2026-11-29 on the same sixty held-out tasks the battery uses, greedy decoding, 4-bit nf4
with fp16 compute, no sampling.

| model | where | hold60 | time for 60 tasks | peak VRAM | cost |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | Charlie, 4-bit | 43/60, 0.717 | 12.0 min | 2.54 GiB | free |
| deepseek-flash | API | 52/60, 0.867 | about 3 min | 0 | about 5 cents |
| Qwen2.5-Coder-1.5B | Charlie, LoRA base | 35/60, 0.583 | about 3 min | under 4 GiB | free |

So a local 4B is nine tasks behind the API model on the same tasks, at four times the wall clock. It is
usable and it is free, which makes it right for offline work and for demonstrating the harness, but it
is not a smarter substitute and it does not remove the need to fix the instrument.

The honest ladder is: 1.5B trains here, 4B infers here and the strongest model we have access to is
still an API model that costs cents per run.

## The free path to a bigger substrate

Free Colab gives one T4 with 16 GB of VRAM. That is enough for Qwen3.5-9B at 4-bit, weights about
5.6 GB, with room for LoRA training at our sequence lengths and it is enough for 14B inference. It is
not enough for Qwen3.8-27B, whose 4-bit weights alone are 16.6 GB.

So the upgrade path that costs nothing is the one already proven: Colab free tier as the GPU, Charlie
as the control plane. The constraint on that path is that only one session runs at a time and it must
be driven by hand or by the CDP harness.
