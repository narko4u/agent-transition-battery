import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert merge_intervals([]) == []
assert merge_intervals(None) == []
assert merge_intervals([[1, 2], [1, 2], [2, 3]]) == [[1, 3]]
assert merge_intervals([[-5, -3], [-4, -2], [-1, 0]]) == [[-5, -2], [-1, 0]]
assert merge_intervals([[5, 7], [1, 2], [2, 4], [6, 9], [-2, 0]]) == [[-2, 0], [1, 4], [5, 9]]
assert merge_intervals([[i, i + 1] for i in range(10000)]) == [[0, 10000]]
