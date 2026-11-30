import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert proper_divisor_sums(-1) == []
assert proper_divisor_sums(0) == [0]
assert proper_divisor_sums(1) == [0, 0]
assert proper_divisor_sums(6) == [0, 0, 1, 1, 3, 1, 6]
assert proper_divisor_sums(10)[10] == 8
assert proper_divisor_sums(30)[30] == 42
