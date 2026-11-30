import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert pos_count(None) == 0
assert pos_count([]) == 0
assert pos_count([1, -2, 0, 3, -4, 5]) == 3
assert pos_count([2, 2, 2, -2, 0]) == 3
assert pos_count([-1, -2, 0, -3]) == 0
assert pos_count(range(-100000, 100001)) == 100000
