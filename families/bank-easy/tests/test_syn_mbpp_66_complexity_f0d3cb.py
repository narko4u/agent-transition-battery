import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert pos_count([]) == 0
assert pos_count([0, -1, -2]) == 0
assert pos_count([1, 2, 3]) == 3
assert pos_count([-1, 0, 1, 2, -3]) == 2
assert pos_count([0.5, -0.5, 1.0]) == 2
assert pos_count([10, -10, 0, 0.1, -0.1]) == 2
