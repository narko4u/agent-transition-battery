import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert top_k([1, 2, 3], 2) == [3, 2]
assert top_k([5, 1, 5, 2], 3) == [5, 5, 2]
assert top_k([], 3) == []
assert top_k([4, 4, 4], 0) == []
assert top_k([-1, -3, -2], 5) == [-1, -2, -3]
assert top_k([10, 9, 8, 7, 6], 3) == [10, 9, 8]
