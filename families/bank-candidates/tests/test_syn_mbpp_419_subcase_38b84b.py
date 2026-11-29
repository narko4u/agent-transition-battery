import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rounded_sum([]) == 0
assert rounded_sum([1.2, 2.8, -3.4]) == 1
assert rounded_sum([0.49, 0.51]) == 1
assert rounded_sum([-0.6, -0.4]) == -1
assert rounded_sum([10, -2.2, -7.8]) == 0
assert rounded_sum([2.5, 3.5]) == 6
