import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert maximize_pairs((1, 2), (3, 4)) == (3, 4)
assert maximize_pairs((5, 1), (2, 8)) == (5, 8)
assert maximize_pairs((-1, -5), (-3, -2)) == (-1, -2)
assert maximize_pairs((7, 7), (7, 3)) == (7, 7)
assert maximize_pairs((0, -1), (0, 0)) == (0, 0)
assert maximize_pairs((10, 2), (4, 9)) == (10, 9)
