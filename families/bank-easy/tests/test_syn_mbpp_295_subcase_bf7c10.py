import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert sum_proper_divisors(1) == 0
assert sum_proper_divisors(2) == 1
assert sum_proper_divisors(6) == 6
assert sum_proper_divisors(12) == 16
assert sum_proper_divisors(28) == 28
assert sum_proper_divisors(36) == 55
