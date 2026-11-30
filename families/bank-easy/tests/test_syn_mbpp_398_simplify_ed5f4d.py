import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert sum_of_digits(0) == 0
assert sum_of_digits(7) == 7
assert sum_of_digits(123) == 6
assert sum_of_digits(909) == 18
assert sum_of_digits(1000) == 1
assert sum_of_digits(987654321) == 45
