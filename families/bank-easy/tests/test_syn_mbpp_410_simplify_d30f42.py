import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert min_val([3, 1, 2]) == 1
assert min_val([-5, -2, -9]) == -9
assert min_val([4]) == 4
assert min_val([2.5, 1.2, 3.8]) == 1.2
assert min_val([10, 3, 7, 3]) == 3
assert min_val([-1.5, 0.0, 2.5]) == -1.5
