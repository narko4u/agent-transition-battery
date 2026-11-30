import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_tuples([(2, 4), (3, 6), (8, 10)], 2) == (0, 2)
assert find_tuples([(5, 10), (15, 20), (25, 30)], 5) == (0, 1, 2)
assert find_tuples([(), (0, 0), (3, 9)], 3) == (1, 2)
assert find_tuples([(1, 2), (3, 4), (5, 6)], 1) == (0, 1, 2)
assert find_tuples([(2, 3), (4, 8), (6, 9)], 2) == (1,)
assert find_tuples([], 7) == ()
