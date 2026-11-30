import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert middle_indices([3, 1, 2]) == (2,)
assert middle_indices([40, 10, 30, 20]) == (3, 2)
assert middle_indices([5]) == (0,)
assert middle_indices([-3, -1, -2]) == (2,)
assert middle_indices([2, 4, 6, 8, 10]) == (2,)
assert middle_indices([100, -100, 0, 50, -50, 25]) == (2, 5)
