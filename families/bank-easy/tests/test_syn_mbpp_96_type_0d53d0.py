import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert divisor(1) == (1, 1)
assert divisor(2) == (2, 3)
assert divisor(6) == (4, 12)
assert divisor(12) == (6, 28)
assert divisor(16) == (5, 31)
assert divisor(97) == (2, 98)
