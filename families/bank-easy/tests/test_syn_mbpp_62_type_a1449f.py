import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert smallest_indices([4, 2, 7, 2]) == (1, 3)
assert smallest_indices([5]) == (0,)
assert smallest_indices([]) == ()
assert smallest_indices([3, 3, 3]) == (0, 1, 2)
assert smallest_indices([-1, 0, -1, 2, -1]) == (0, 2, 4)
assert smallest_indices([10, 9, 8, 9, 8]) == (2, 4)
