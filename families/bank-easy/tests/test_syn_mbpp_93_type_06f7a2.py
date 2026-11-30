import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert power_digit_count(2, 10) == 4
assert power_digit_count(3, 0) == 1
assert power_digit_count(10, 3) == 4
assert power_digit_count(9, 5) == 5
assert power_digit_count(1, 100) == 1
assert power_digit_count(7, 4) == 4
