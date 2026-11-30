import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rotate([], 3) == []
assert rotate(None, -2) == []
assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
assert rotate([1, 2, 3, 4, 5], -2) == [3, 4, 5, 1, 2]
assert rotate([7, 7, 7, -7, 7], 7) == [-7, 7, 7, 7, 7]
assert rotate(list(range(1000)), 12345) == list(range(655, 1000)) + list(range(655))
