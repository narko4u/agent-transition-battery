import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_sublist([], []) is True
assert is_sublist([], [0]) is False
assert is_sublist(None, []) is False
assert is_sublist([1, 2], None) is False
assert is_sublist([1, 2, 1, 2, 1], [2, 1, 2]) is True
assert is_sublist([0] * 10000 + [-1, -2, -1, -2] + [0] * 10000, [-1, -2, -1]) is True
