import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert digit_sum(0) == 0
assert digit_sum(7) == 7
assert digit_sum(10) == 1
assert digit_sum(12345) == 15
assert digit_sum(9999) == 36
assert digit_sum(1000000) == 1
