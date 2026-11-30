#!/usr/bin/env python3
"""P-013: does execution-gated sampling beat a single attempt, on the same tasks, with the same weights?

Paired by task. Arm A is one greedy attempt. Arm B is up to three attempts with the task's own tests
deciding, which is the cheapest form of the verifier thesis and the only inference-time lever the
literature supports with measured gains.

Both arms run inside one pass per task, so the comparison cannot drift with time or temperature.

Rule, fixed before the run: adopt only if arm B beats arm A by at least five points paired, with the
lower bound of the McNemar interval above zero.

Run:
  python3 tools/paired_bon.py --family families/bank-hard --limit 110 --samples 3 --out ../work/p013.json
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from math import comb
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
    with tempfile.TemporaryDirectory(prefix='pbon-') as td:
        p = Path(td)
        (p / 'solution.py').write_text(code)
        t = p / Path(test_path).name
        t.write_text(Path(test_path).read_text())
        try:
            return subprocess.run([sys.executable, str(t)], cwd=td, capture_output=True,
                                  timeout=timeout).returncode == 0
        except subprocess.TimeoutExpired:
            return False


def mcnemar(b, c):
    """Exact two-sided binomial p for discordant pairs b and c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(comb(n, i) for i in range(k + 1)) / (2 ** n)
    return min(1.0, 2 * tail)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--family', default='families/bank-hard')
    ap.add_argument('--limit', type=int, default=110)
    ap.add_argument('--samples', type=int, default=3)
    ap.add_argument('--max-new', type=int, default=360)
    ap.add_argument('--model', default='Qwen/Qwen3-4B-Instruct-2507')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
    q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type='nf4',
                           bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True)
    tok = AutoTokenizer.from_pretrained(a.model)
    model = AutoModelForCausalLM.from_pretrained(a.model, quantization_config=q,
                                                 device_map={'': 0}, dtype=torch.float16).eval()

    fam = ROOT / a.family
    tasks = json.loads((fam / 'family.json').read_text())['tasks'][:a.limit]
    rows, t0 = {}, time.time()
    a_only = b_only = both = neither = 0

    for i, t in enumerate(tasks, 1):
        user = 'Task: %s\n\nDefine exactly the function named %s.' % (t['spec'], t.get('entry'))
        prompt = tok.apply_chat_template([{'role': 'system', 'content': SYS},
                                          {'role': 'user', 'content': user}],
                                         tokenize=False, add_generation_prompt=True)
        ids = tok(prompt, return_tensors='pt', truncation=True, max_length=1600).to('cuda')
        solved_at, codes = None, []
        for k in range(a.samples):
            kw = dict(max_new_tokens=a.max_new, pad_token_id=tok.eos_token_id)
            if k == 0:
                kw.update(do_sample=False)
            else:
                torch.manual_seed(500 + k)
                kw.update(do_sample=True, temperature=0.8, top_p=0.95)
            with torch.no_grad():
                out = model.generate(**ids, **kw)
            code = extract(tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True))
            codes.append(code)
            if grade(code, fam / t['tests']):
                solved_at = k
                break

        arm_a = solved_at == 0
        arm_b = solved_at is not None
        if arm_a and arm_b:
            both += 1
        elif arm_a:
            a_only += 1
        elif arm_b:
            b_only += 1
        else:
            neither += 1
        rows[t['id']] = {'solved_at': solved_at, 'arm_a': arm_a, 'arm_b': arm_b}
        print('%d/%d  A %d  B %d  (+%d)  %.1f min' % (i, len(tasks), both + a_only, both + b_only,
                                                      b_only - a_only, (time.time() - t0) / 60),
              flush=True)

    n = len(rows)
    res = {'protocol': 'P-013', 'model': a.model, 'family': a.family, 'tasks': n,
           'samples': a.samples, 'arm_a': round((both + a_only) / n, 4),
           'arm_b': round((both + b_only) / n, 4),
           'delta_points': round(100 * (b_only - a_only) / n, 2),
           'discordant_a_only': a_only, 'discordant_b_only': b_only,
           'mcnemar_p': round(mcnemar(a_only, b_only), 4),
           'minutes': round((time.time() - t0) / 60, 1), 'rows': rows}
    Path(a.out).write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != 'rows'}))


if __name__ == '__main__':
    main()
