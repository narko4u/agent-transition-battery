#!/usr/bin/env python3
"""Task framing and scoring, with no optimiser attached.

The scorer must never import the thing it is scoring. This module holds the seed
instruction, the prompt builder and the per-assertion score so that measurement
tools can run in an environment where the optimiser is not installed.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path


SEED = {
    "instruction": (
        "You write one Python function per task. Read the whole task before writing.\n"
        "Rules learned the hard way:\n"
        "- Read every constraint, especially about types, duplicates, order and empty input.\n"
        "- Prefer the standard library over hand-rolled loops.\n"
        "- Keep duplicates when the task does not say to remove them.\n"
        "- Return only Python code in one fenced block, defining exactly the named function."
    ),
    "checklist": (
        "Before returning, check: right function name, no prints instead of returns, "
        "no module-level side effects, every stated constraint honoured."
    ),
}


def prompt_for(candidate):
    return candidate["instruction"].strip() + "\n\nChecklist:\n" + candidate["checklist"].strip()


def score_dense(code, test_path):
    """Partial credit: how far into the assertions the candidate got."""
    text = Path(test_path).read_text()
    total = max(1, len(re.findall(r"^\s*assert\b", text, re.M)))
    with tempfile.TemporaryDirectory(prefix="gp2-") as td:
        p = Path(td)
        (p / "solution.py").write_text(code)
        t = p / "tests.py"
        t.write_text(text)
        try:
            r = subprocess.run([sys.executable, str(t)], cwd=td,
                               capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            return 0.0, "timed out after 30s"
        if r.returncode == 0:
            return 1.0, "all %d assertions passed" % total
        err = (r.stderr or r.stdout or "")
        # The traceback names the failing line inside tests.py; count asserts before it.
        hit = re.search(r'tests\.py", line (\d+)', err)
        reached = 0
        if hit:
            upto = "\n".join(text.splitlines()[: int(hit.group(1))])
            reached = len(re.findall(r"^\s*assert\b", upto, re.M))
        score = max(0.0, (reached - 1) / total) if hit else 0.0
        tail = "\n".join(err.strip().splitlines()[-5:])[-600:]
        return round(min(score, 0.99), 4), "failed at assertion %d of %d: %s" % (
            max(reached, 1), total, tail)
