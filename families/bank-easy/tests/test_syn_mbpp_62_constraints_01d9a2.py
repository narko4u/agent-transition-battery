import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert smallest_num([3, 1, 2]) == 1
assert smallest_num(None) is None
assert smallest_num([]) is None
assert smallest_num([5, -2, -2, 0]) == -2
assert smallest_num([4, 4, 4]) == 4
assert smallest_num(list(range(1000, 0, -1))) == 1
