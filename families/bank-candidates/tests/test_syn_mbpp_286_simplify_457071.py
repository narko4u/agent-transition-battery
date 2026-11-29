import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert max_sub_array_sum_repeated([1, 2, 3], 1) == 6
assert max_sub_array_sum_repeated([-2, 1, -3, 4, -1, 2, 1, -5, 4], 1) == 6
assert max_sub_array_sum_repeated([1, -2, 3], 2) == 5
assert max_sub_array_sum_repeated([-1, -2, -3], 2) == -1
assert max_sub_array_sum_repeated([0, -1, 0], 2) == 0
assert max_sub_array_sum_repeated([5, -10, 5], 2) == 10
