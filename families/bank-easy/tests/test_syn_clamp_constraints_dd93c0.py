import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert clamp(5, 1, 10) == 5
assert clamp(-5, -3, 2) == -3
assert clamp([], 0, 1) == []
assert clamp(None, 0, 1) is None
assert clamp([2, 2, -5, 10], 0, 3) == [2, 2, 0, 3]
assert clamp(10**100, -(10**50), 10**50) == 10**50
