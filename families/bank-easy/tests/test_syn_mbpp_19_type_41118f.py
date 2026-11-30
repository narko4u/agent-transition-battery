import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert first_duplicate_indices([1, 2, 3, 4]) is None
assert first_duplicate_indices([5, 6, 5, 6]) == (0, 2)
assert first_duplicate_indices([1, 1, 2, 1]) == (0, 1)
assert first_duplicate_indices([10, 20, 30, 20, 10]) == (1, 3)
assert first_duplicate_indices([]) is None
assert first_duplicate_indices([4, 4, 4, 4]) == (0, 1)
