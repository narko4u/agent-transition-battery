import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
assert rotate([1, 2, 3, 4, 5], -2) == [3, 4, 5, 1, 2]
assert rotate([1, 2, 3], 7) == [3, 1, 2]
assert rotate([], 4) == []
assert rotate([9], -100) == [9]
assert rotate([1, 2, 3, 4], 0) == [1, 2, 3, 4]
