import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_sublist_indices([1, 2, 3, 4, 3, 4], [3, 4]) == (2, 4)
assert is_sublist_indices([1, 2, 3], [4]) == ()
assert is_sublist_indices([1, 1, 1, 1], [1, 1]) == (0, 1, 2)
assert is_sublist_indices([], []) == (0,)
assert is_sublist_indices([1, 2, 1, 2, 1], [1, 2, 1]) == (0, 2)
assert is_sublist_indices([], [1]) == ()
