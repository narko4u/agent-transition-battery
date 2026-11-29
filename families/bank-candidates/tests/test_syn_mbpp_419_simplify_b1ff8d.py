import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert round_and_sum([1.2, 2.7, 3.4]) == 21
assert round_and_sum([0.4, 1.6]) == 4
assert round_and_sum([-1.2, -2.7]) == -8
assert round_and_sum([5.0]) == 5
assert round_and_sum([]) == 0
assert round_and_sum([10.1, 10.1, 10.1]) == 90
