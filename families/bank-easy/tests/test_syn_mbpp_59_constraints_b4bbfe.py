import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_octagonal([]) == []
assert is_octagonal(None) == []
assert is_octagonal([1, 2, 3]) == [1, 8, 21]
assert is_octagonal([3, 3, 1]) == [21, 21, 1]
assert is_octagonal([-2, 0, None, 4]) == [40]
assert is_octagonal([10**6]) == [2999998000000]
