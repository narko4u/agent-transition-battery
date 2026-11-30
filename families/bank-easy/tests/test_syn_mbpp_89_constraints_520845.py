import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert closest_num([], 5) is None
assert closest_num(None, 5) is None
assert closest_num([5, 5, 3, 3, 4], 5) == 4
assert closest_num([-10, -3, -7, -3], -5) == -7
assert closest_num(list(range(100000)), 54321) == 54320
assert closest_num([2, 4, 6], 2) is None
