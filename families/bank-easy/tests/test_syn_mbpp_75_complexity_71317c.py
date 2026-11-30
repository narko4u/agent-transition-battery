import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_tuples([(1, 2), (2, 4), (3, 6), (4, 5)], 2) == [(2, 4)]
assert find_tuples([(0, 0), (0, 4), (6, 9), (12, 18)], 3) == [(0, 0), (6, 9), (12, 18)]
assert find_tuples([(), (2, 4), (5,), (6, 8)], 2) == [(), (2, 4), (6, 8)]
assert find_tuples([], 5) == []
assert find_tuples([(10, 20, 30), (1, 2, 3), (0, 0, 0)], 10) == [(10, 20, 30), (0, 0, 0)]
assert find_tuples([(-2, 4), (-3, 6), (4, -10)], 2) == [(-2, 4), (4, -10)]
