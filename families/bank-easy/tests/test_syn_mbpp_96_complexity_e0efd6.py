import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert divisor(1) == 1
assert divisor(2) == 2
assert divisor(12) == 6
assert divisor(36) == 9
assert divisor(97) == 2
assert divisor(100) == 9
