import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert max_difference([(1, 5)]) == (0, 4)
assert max_difference([(2, 9), (10, 1), (4, 4)]) == (1, 9)
assert max_difference([(1, 5), (10, 2), (0, 8), (2, 3)]) == (1, 8)
assert max_difference([(-2, 3), (-10, -1), (5, 5)]) == (1, 9)
assert max_difference([(1.5, 2.0), (4.0, 1.0), (3.0, 3.0)]) == (1, 3.0)
assert max_difference([(2, 2), (5, 5), (9, 9)]) == (0, 0)
