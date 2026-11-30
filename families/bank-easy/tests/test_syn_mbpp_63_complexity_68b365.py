import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert max_difference([(3, 8)]) == 5
assert max_difference([(10, 2), (4, 4)]) == 8
assert max_difference([(1, 9), (20, 18), (7, 7)]) == 8
assert max_difference([(-3, 2), (5, -5)]) == 10
assert max_difference([(0, 0), (0, 7), (7, 0)]) == 7
assert max_difference([]) == 0
