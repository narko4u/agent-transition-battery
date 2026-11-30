import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert clamp_info(5, 1, 10) == (5, 0)
assert clamp_info(-3, 1, 10) == (1, -1)
assert clamp_info(42, 1, 10) == (10, 1)
assert clamp_info(1, 1, 10) == (1, 0)
assert clamp_info(10, 1, 10) == (10, 0)
assert clamp_info(7, 7, 7) == (7, 0)
