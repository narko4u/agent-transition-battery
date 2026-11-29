import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert aggregate_tuples([]) == []
assert aggregate_tuples([(1, 2), (3, 4)]) == [3, 7]
assert aggregate_tuples([(0,)]) == [0]
assert aggregate_tuples([(-1, 1), (5, -2, 3)]) == [0, 6]
assert aggregate_tuples([(10, 20, 30)]) == [60]
assert aggregate_tuples([(1,), (2,), (3,)]) == [1, 2, 3]
