#!/usr/bin/env python3
"""Can Charlie train a 4B model in 4-bit on a 4GB card?

Loads the already-cached Qwen3-4B-Instruct, attaches LoRA, runs real forward and backward
passes at the sequence length our battery uses and reports peak VRAM. No API calls.

  ~/miniconda3/envs/empire/bin/python tools/vram_probe.py --model Qwen/Qwen3-4B-Instruct-2507
"""
import argparse
import json
import time

import torch


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="Qwen/Qwen3-4B-Instruct-2507")
    ap.add_argument("--len", type=int, default=640)
    ap.add_argument("--steps", type=int, default=3)
    ap.add_argument("--batch", type=int, default=1)
    ap.add_argument("--compute", choices=["bf16", "fp16"], default="fp16")
    a = ap.parse_args()

    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

    print("cuda:", torch.cuda.is_available(), torch.cuda.get_device_name(0))
    quant = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                               bnb_4bit_compute_dtype=(torch.float16 if a.compute == "fp16" else torch.bfloat16),
                               bnb_4bit_use_double_quant=True)
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(a.model)
    model = AutoModelForCausalLM.from_pretrained(a.model, quantization_config=quant,
                                                 device_map={"": 0}, torch_dtype=(torch.float16 if a.compute == "fp16" else torch.bfloat16))
    print("loaded in %.1fs, weight footprint %.2f GiB"
          % (time.time() - t0, model.get_memory_footprint() / 2**30))
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
    model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                                             target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
                                             task_type="CAUSAL_LM"))
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total = sum(p.numel() for p in model.parameters())
    print("trainable %s of %s = %.4f%%" % (trainable, total, 100 * trainable / total))

    prompt = ("### Task\nWrite a Python function that returns the sum of two integers.\n"
              "### Solution\n```python\ndef add(a, b):\n    return a + b\n```\n")
    batch = tok([prompt] * a.batch, return_tensors="pt", truncation=True, max_length=a.len,
                padding="max_length").to("cuda")
    labels = batch["input_ids"].clone()
    labels[batch["attention_mask"] == 0] = -100
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-4)

    torch.cuda.reset_peak_memory_stats()
    for i in range(a.steps):
        t1 = time.time()
        out = model(**batch, labels=labels)
        out.loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        torch.cuda.synchronize()
        print("step %d loss %.4f %.1fs peak %.2f GiB reserved %.2f GiB"
              % (i, out.loss.item(), time.time() - t1,
                 torch.cuda.max_memory_allocated() / 2**30,
                 torch.cuda.max_memory_reserved() / 2**30))
    print(json.dumps({"model": a.model, "compute": a.compute, "len": a.len, "batch": a.batch, "trainable": trainable,
                      "peak_alloc_gib": round(torch.cuda.max_memory_allocated() / 2**30, 2),
                      "peak_reserved_gib": round(torch.cuda.max_memory_reserved() / 2**30, 2)}))


if __name__ == "__main__":
    main()
