import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert top_k_indices([3, 1, 4, 1, 5], 2) == [4, 2]
assert top_k_indices([3, 1, 4, 1, 5], 0) == []
assert top_k_indices([3, 1, 4, 1, 5], 10) == [4, 2, 0, 1, 3]
assert top_k_indices([2, 2, 1], 2) == [0, 1]
assert top_k_indices([-1, -3, -2], 2) == [0, 2]
assert top_k_indices([1, 1], 5) == [0, 1]
