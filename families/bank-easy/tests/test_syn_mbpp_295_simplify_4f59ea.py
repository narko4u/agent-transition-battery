import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert sum_div(1) == 0
assert sum_div(2) == 1
assert sum_div(6) == 6
assert sum_div(8) == 7
assert sum_div(12) == 16
assert sum_div(28) == 28
