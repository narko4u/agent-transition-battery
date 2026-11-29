import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert perfect_numbers_sum(1) == 0
assert perfect_numbers_sum(5) == 0
assert perfect_numbers_sum(6) == 6
assert perfect_numbers_sum(27) == 6
assert perfect_numbers_sum(28) == 34
assert perfect_numbers_sum(1000) == 530
