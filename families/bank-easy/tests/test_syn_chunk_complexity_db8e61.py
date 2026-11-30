import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert chunk([], 3) == []
assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
assert chunk((1, 2, 3), 3) == [[1, 2, 3]]
assert chunk(iter([1, 2, 3, 4]), 3) == [[1, 2, 3], [4]]
assert chunk([1, 2], 1) == [[1], [2]]
assert chunk(iter(()), 5) == []
