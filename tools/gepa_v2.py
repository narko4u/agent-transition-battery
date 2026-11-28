#!/usr/bin/env python3
"""GEPA v2: the five fixes from P-004's failure, in one experiment.

What changed against v1, and why:
  1. Dense score. Partial credit for the assert that failed, not binary pass.
     A binary metric on 60 tasks rewards flipping the cheapest failure.
  2. Internal split. 40 train / 20 validation inside the dev family, so a
     candidate is accepted on data it was not proposed against.
  3. Two text components, instruction and checklist, so the search can move
     procedure as well as wording.
  4. Ceiling tasks dropped from the training split only. Tasks the seed already
     passes carry no signal and inflate variance.
  5. Nothing from the evaluation families is visible here at any point.

  python3 tools/gepa_v2.py --max-calls 700 --out runs/gepa-v2.json
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import gepa
from gepa import EvaluationBatch, GEPAAdapter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lm import Meter, extract_code  # noqa: E402
from solver import SEED, prompt_for, score_dense  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FAMILY = "families/mbpp-practice60"

# SEED, prompt_for and score_dense now live in tools/solver.py so that
# measurement tools do not need the optimiser installed.


