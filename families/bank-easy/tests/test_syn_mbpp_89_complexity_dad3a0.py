import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert closest_num([1, 5, 9], 7) == 5
assert closest_num([10, 20, 30], 5) is None
assert closest_num([-5, -2, 0, 3], 1) == 0
assert closest_num([4, 4, 8], 4) is None
assert closest_num([2, 7, 7, 10], 8) == 7
assert closest_num([], 5) is None
