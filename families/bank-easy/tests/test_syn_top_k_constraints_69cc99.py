import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert top_k([], 3) == []
assert top_k(None, 2) == []
assert top_k([4, 4, 2, 4, 1], 3) == [4, 4, 4]
assert top_k([-5, -1, -3, -2], 2) == [-1, -2]
assert top_k([5, 1, 5, 3, 2], 10) == [5, 5, 3, 2, 1]
assert top_k(list(range(1000)), 3) == [999, 998, 997]
