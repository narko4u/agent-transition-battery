#!/usr/bin/env python3
"""P-015 stage one: harvest verified traces, free, on Charlie.

Samples solutions for bank tasks with the local 4B, executes each against the task's own tests, and keeps
only traces that pass. A trace is (task, spec, entry, code, sample index). Rejected samples are counted, not
stored, because the corpus is for imitation and the negative set has no use until we train a verifier.

Resumable: every accepted trace is appended to the JSONL immediately, and a finished task id is recorded in a
sidecar so a resumed run skips it. That is the run-level self-healing from WRIGHT-TOOLS.md, applied to itself.

Run:
  python3 tools/harvest.py --limit 120 --samples 3 --out ../work/p015-traces.jsonl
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
    with tempfile.TemporaryDirectory(prefix='harv-') as td:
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
    ap.add_argument('--family', default='families/bank-hard')
    ap.add_argument('--limit', type=int, default=120)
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
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done_path = out.with_suffix('.done')
    done = set(done_path.read_text().split()) if done_path.exists() else set()

    kept = rejected = 0
    t0 = time.time()
    for i, t in enumerate(tasks, 1):
        if t['id'] in done:
            continue
        user = 'Task: %s\n\nDefine exactly the function named %s.' % (t['spec'], t.get('entry'))
        prompt = tok.apply_chat_template([{'role': 'system', 'content': SYS},
                                          {'role': 'user', 'content': user}],
                                         tokenize=False, add_generation_prompt=True)
        ids = tok(prompt, return_tensors='pt', truncation=True, max_length=1600).to('cuda')
        for k in range(a.samples):
            kw = dict(max_new_tokens=a.max_new, pad_token_id=tok.eos_token_id)
            if k == 0:
                kw.update(do_sample=False)
            else:
                torch.manual_seed(900 + k)
                kw.update(do_sample=True, temperature=0.8, top_p=0.95)
            with torch.no_grad():
                o = model.generate(**ids, **kw)
            code = extract(tok.decode(o[0][ids['input_ids'].shape[1]:], skip_special_tokens=True))
            if grade(code, fam / t['tests']):
                with out.open('a') as f:
                    f.write(json.dumps({'task_id': t['id'], 'spec': t['spec'], 'entry': t.get('entry'),
                                        'tests': t['tests'], 'code': code, 'sample': k,
                                        'model': a.model, 'arms': 'verified_exec'}) + '\n')
                kept += 1
            else:
                rejected += 1
        with done_path.open('a') as f:
            f.write(t['id'] + '\n')
        print('%d/%d task %s kept %d rejected %d %.1f min' % (i, len(tasks), t['id'], kept, rejected,
                                                              (time.time() - t0) / 60), flush=True)

    print(json.dumps({'tasks': len(tasks), 'kept': kept, 'rejected': rejected,
                      'yield': round(kept / max(kept + rejected, 1), 3),
                      'minutes': round((time.time() - t0) / 60, 1), 'out': str(out)}))


if __name__ == '__main__':
    main()
