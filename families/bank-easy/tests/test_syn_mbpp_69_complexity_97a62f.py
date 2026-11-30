import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_sublist([], []) == True
assert is_sublist([1, 2, 3], []) == True
assert is_sublist([1, 2], [1, 2, 3]) == False
assert is_sublist([1, 2, 3, 4, 5], [2, 3, 4]) == True
assert is_sublist([1, 2, 1, 2, 3], [1, 2, 3]) == True
assert is_sublist([1, 2, 3, 4], [2, 4]) == False
