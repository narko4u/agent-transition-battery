import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert first_longest_index([]) == -1
assert first_longest_index([[]]) == 0
assert first_longest_index([[1, 2], [3], [4, 5, 6]]) == 2
assert first_longest_index([[1], [2, 3], [4, 5]]) == 1
assert first_longest_index([[1, 2, 3], [4, 5, 6]]) == 0
assert first_longest_index([[], [9], [1, 2], [3, 4]]) == 2
