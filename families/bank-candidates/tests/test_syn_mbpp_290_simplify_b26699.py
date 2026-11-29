import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert max_length([[1, 2, 3], [4, 5]]) == 3
assert max_length([[1], [2, 3], [4, 5, 6]]) == 3
assert max_length([[]]) == 0
assert max_length([[1, 2], [3, 4]]) == 2
assert max_length([]) == 0
assert max_length([[], [1], []]) == 1
