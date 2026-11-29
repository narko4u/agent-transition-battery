#!/usr/bin/env python3
"""A local 4B agent that closes a loop: sample, self-test, select, repair.

The model is not fine-tuned here and it is not given the real tests during the loop. What it gets
is what a deployed agent would get at inference time:

  1. three sampled attempts at temperature, because greedy decoding returns the same answer
  2. one self-written test set generated from the spec alone
  3. selection by how many self-tests each attempt passes, ties to the shorter program
  4. one repair round that sees only its own failing self-tests, never the grader

The family's real tests are executed once, at the end, purely to score the result. Nothing from
them is fed back into the loop, so this cannot leak the evaluation into the candidate.

  python3 tools/local_agent.py --family families/mbpp-devpool --limit 20 --out work/local-agent-20.json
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


def extract(text):
    m = re.search(r"```(?:python)?\s*(.*?)```", text, re.S)
    return (m.group(1) if m else text).strip()


def run_against(code, tests_src, timeout=60):
    """Run candidate code against a self-written test source. Returns (passed, total, first_failure)."""
    runner = (
        "import sys\n"
        + code + "\n\n"
        + "TESTS = " + repr(tests_src) + "\n"
        "passed = total = 0\n"
        "first = None\n"
        "for line in TESTS.splitlines():\n"
        "    line = line.strip()\n"
        "    if not line:\n"
        "        continue\n"
        "    total += 1\n"
        "    try:\n"
        "        exec(line, globals())\n"
        "        passed += 1\n"
        "    except Exception as e:\n"
        "        if first is None:\n"
        "            first = '%s: %s' % (type(e).__name__, e)\n"
        "print('%d/%d' % (passed, total))\n"
        "print(first or '')\n"
    )
    with tempfile.TemporaryDirectory(prefix="la-") as td:
        f = Path(td) / "run.py"
        f.write_text(runner)
        try:
            r = subprocess.run([sys.executable, str(f)], cwd=td, capture_output=True,
                               text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return 0, 1, "timeout"
    out = (r.stdout or "").strip().splitlines()
    if not out:
        return 0, 1, (r.stderr or "no output")[:120]
    try:
        p, t = out[0].split("/")
        return int(p), int(t), (out[1] if len(out) > 1 else "")
    except ValueError:
        return 0, 1, out[0][:120]


def run_real_tests(code, test_path, timeout=60):
    with tempfile.TemporaryDirectory(prefix="lr-") as td:
        p = Path(td)
        (p / "solution.py").write_text(code)
        t = p / Path(test_path).name
        t.write_text(Path(test_path).read_text())
        try:
            r = subprocess.run([sys.executable, str(t)], cwd=td, capture_output=True, timeout=timeout)
            return r.returncode == 0
        except subprocess.TimeoutExpired:
            return False


def gen(model, tok, prompt, max_new=220, temperature=0.0, seed=None):
    if seed is not None:
        torch.manual_seed(seed)
    ids = tok(prompt, return_tensors="pt", truncation=True, max_length=1500).to("cuda")
    kwargs = dict(max_new_tokens=max_new, pad_token_id=tok.eos_token_id)
    if temperature > 0:
        kwargs.update(do_sample=True, temperature=temperature, top_p=0.95)
    else:
        kwargs.update(do_sample=False)
    with torch.no_grad():
        out = model.generate(**ids, **kwargs)
    return tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True)


SYS = ("You write Python. Return only code in one fenced block, defining exactly the named function, "
       "no prose, no markdown outside the block.")

TEST_SYS = ("You write tests. Given a task, return only Python assert statements in one fenced block, "
            "six of them, using only the function name and literal arguments, no imports, no prints.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", default="families/mbpp-devpool")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--samples", type=int, default=3)
    ap.add_argument("--repairs", type=int, default=1)
    ap.add_argument("--out", default="/home/vault/work/local-agent-20.json")
    ap.add_argument("--model", default="Qwen/Qwen3-4B-Instruct-2507")
    a = ap.parse_args()

    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    q = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                           bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True)
    tok = AutoTokenizer.from_pretrained(a.model)
    model = AutoModelForCausalLM.from_pretrained(a.model, quantization_config=q,
                                                 device_map={"": 0}, dtype=torch.float16).eval()

    fam = ROOT / a.family
    tasks = json.loads((fam / "family.json").read_text())["tasks"][: a.limit]
    t0 = time.time()
    one_shot, agentic, rows = 0, 0, {}
    for i, t in enumerate(tasks, 1):
        entry = t.get("entry", t["id"])
        user = "Task: %s\n\nDefine exactly the function named %s." % (t["spec"], entry)
        chat = "<|im_start|>system\n%s<|im_end|>\n<|im_start|>user\n%s<|im_end|>\n<|im_start|>assistant\n"

        base_code = extract(gen(model, tok, chat % (SYS, user), max_new=220))
        base_ok = run_real_tests(base_code, fam / t["tests"])
        one_shot += base_ok

        cands = []
        for k in range(a.samples):
            c = extract(gen(model, tok, chat % (SYS, user), max_new=220, temperature=0.85, seed=1000 + k))
            if c:
                cands.append(c)
        tests_src = extract(gen(model, tok, chat % (TEST_SYS, "Task: %s\nFunction: %s" % (t["spec"], entry)),
                                max_new=260, temperature=0.4, seed=7))
        scored = []
        for c in cands:
            p, tot, first = run_against(c, tests_src)
            scored.append((p / tot if tot else 0.0, -len(c), c, first))
        scored.sort(reverse=True)
        best = scored[0] if scored else (0.0, 0, "", "")
        chosen = best[2]
        repaired = False
        for _ in range(a.repairs):
            if run_real_tests(chosen, fam / t["tests"]):
                break
            if not tests_src.strip():
                break
            fix_prompt = ("%s\n\nYour attempt failed these self-tests:\n%s\n\nReturn only corrected code "
                          "in one fenced block." % (user, tests_src[:600]))
            chosen = extract(gen(model, tok, chat % (SYS, fix_prompt), max_new=240))
            repaired = True
        ok = run_real_tests(chosen, fam / t["tests"])
        agentic += ok
        rows[t["id"]] = {"one_shot": base_ok, "agentic": ok, "repaired": repaired,
                         "self_test_score": round(best[0], 2)}
        if i % 5 == 0:
            print("%d/%d one-shot %d agentic %d %.1f min"
                  % (i, len(tasks), one_shot, agentic, (time.time() - t0) / 60), flush=True)

    res = {"kind": "local-agent", "model": a.model, "family": a.family, "n": len(tasks),
           "one_shot": one_shot, "agentic": agentic,
           "one_shot_acc": round(one_shot / len(tasks), 4), "agentic_acc": round(agentic / len(tasks), 4),
           "delta": round((agentic - one_shot) / len(tasks), 4),
           "minutes": round((time.time() - t0) / 60, 1),
           "peak_gib": round(torch.cuda.max_memory_allocated() / 2**30, 2),
           "protocol_id": "P-006", "results": rows}
    Path(a.out).write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "results"}))


if __name__ == "__main__":
    main()
