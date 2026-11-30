import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert chunk_ranges([], 3) == []
assert chunk_ranges([10, 20, 30, 40, 50], 2) == [(0, 2), (2, 4), (4, 5)]
assert chunk_ranges("abcde", 2) == [(0, 2), (2, 4), (4, 5)]
assert chunk_ranges([1, 2, 3], 3) == [(0, 3)]
assert chunk_ranges([1, 2, 3], 5) == [(0, 3)]
assert chunk_ranges(range(7), 4) == [(0, 4), (4, 7)]
