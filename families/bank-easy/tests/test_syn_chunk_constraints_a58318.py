import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert chunk([], 3) == []
assert chunk(None, 2) == []
assert chunk([1, 1, 2, 2, 2], 2) == [[1, 1], [2, 2], [2]]
assert chunk([-1, -2, -3, -4, -5], 3) == [[-1, -2, -3], [-4, -5]]
assert chunk(list(range(1000)), 300) == [list(range(0, 300)), list(range(300, 600)), list(range(600, 900)), list(range(900, 1000))]
assert chunk((1, 2, 3, 4, 5), 2) == [[1, 2], [3, 4], [5]]
