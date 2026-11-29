import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert min_numeric([3, 'a', 1.5, None]) == 1.5
assert min_numeric([]) is None
assert min_numeric(['x', None, True, False]) is None
assert min_numeric([True, 2, -1.5]) == -1.5
assert min_numeric([5, 2.0, -3, 4]) == -3
assert min_numeric([10, 9.5, 9, 9.0]) == 9
