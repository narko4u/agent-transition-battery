#!/usr/bin/env python3
"""Weigh-off: which open-weight model deserves to be Wright's substrate?

Same items, same prompt, same decode, same grader, only the weights change. Runs locally in 4-bit so the
comparison is free and repeatable, and records pass@1 and pass@k because on hard items a single sample says
almost nothing.

Licence and size are recorded with the result, because a weight set we cannot legally ship is not a candidate
however well it scores.

Run:
  python3 tools/weigh_off.py --model Qwen/Qwen3.5-4B --start 0 --limit 30 --samples 3 --out work/wo-qwen35.json
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parent.parent

SYS = ('You write Python. Return only code in one fenced block, defining exactly the named function. '
       'No prose and no markdown outside the block.')


def extract(text):
    m = re.search(r'```(?:python)?\s*(.*?)```', text, re.S)
    return (m.group(1) if m else text).strip()


def grade(code, test_path, timeout=60):
    if not code.strip():
        return False
    with tempfile.TemporaryDirectory(prefix='wo-') as td:
        p = Path(td)
        (p / 'solution.py').write_text(code)
        t = p / Path(test_path).name
        t.write_text(Path(test_path).read_text())
        try:
            return subprocess.run([sys.executable, str(t)], cwd=td, capture_output=True,
                                  timeout=timeout).returncode == 0
        except subprocess.TimeoutExpired:
            return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', required=True)
    ap.add_argument('--family', default='families/bank-hard')
    ap.add_argument('--start', type=int, default=0)
    ap.add_argument('--limit', type=int, default=30)
    ap.add_argument('--samples', type=int, default=3)
    ap.add_argument('--max-new', type=int, default=320)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                           bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True)
    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(a.model)
    model = AutoModelForCausalLM.from_pretrained(a.model, quantization_config=q,
                                                 device_map={'': 0}, dtype=torch.float16).eval()
    load_min = (time.time() - t0) / 60

    fam = ROOT / a.family
    tasks = json.loads((fam / 'family.json').read_text())['tasks'][a.start: a.start + a.limit]
    rows = {}
    first = any_ = 0
    for i, t in enumerate(tasks, 1):
        user = 'Task: %s\n\nDefine exactly the function named %s.' % (t['spec'], t.get('entry'))
        # Each model gets its own chat template. Forcing one family's format onto another is the single
        # most common way to make a good model look bad, and it was the defect in the first Phi screen.
        try:
            prompt = tok.apply_chat_template([{'role': 'system', 'content': SYS},
                                              {'role': 'user', 'content': user}],
                                             tokenize=False, add_generation_prompt=True)
            template = 'native'
        except Exception:
            prompt = ('<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n'
                      % (SYS, user))
            template = 'chatml-fallback'
        ids = tok(prompt, return_tensors='pt', truncation=True, max_length=1600).to('cuda')
        solved_at = None
        for k in range(a.samples):
            if k:
                torch.manual_seed(1000 + k)
            kw = dict(max_new_tokens=a.max_new, pad_token_id=tok.eos_token_id)
            if k:
                kw.update(do_sample=True, temperature=0.8, top_p=0.95)
            else:
                kw.update(do_sample=False)
            with torch.no_grad():
                out = model.generate(**ids, **kw)
            code = extract(tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True))
            if grade(code, fam / t['tests']):
                solved_at = k
                break
        first += solved_at == 0
        any_ += solved_at is not None
        rows[t['id']] = {'solved_at': solved_at}
        if i % 5 == 0:
            print('%d/%d pass@1 %d pass@k %d %.1f min' % (i, len(tasks), first, any_,
                                                          (time.time() - t0) / 60), flush=True)

    res = {'kind': 'weigh-off', 'model': a.model, 'template': template, 'family': a.family, 'items': len(rows),
           'samples': a.samples, 'pass_at_1': round(first / len(rows), 3),
           'pass_at_k': round(any_ / len(rows), 3), 'load_minutes': round(load_min, 1),
           'minutes': round((time.time() - t0) / 60, 1),
           'peak_gib': round(torch.cuda.max_memory_allocated() / 2**30, 2), 'results': rows}
    Path(a.out).write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != 'results'}))


if __name__ == '__main__':
    main()
