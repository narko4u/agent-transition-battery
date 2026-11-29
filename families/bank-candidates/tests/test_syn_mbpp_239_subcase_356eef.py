import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert count_growth_pairs(1) == 0
assert count_growth_pairs(2) == 1
assert count_growth_pairs(3) == 2
assert count_growth_pairs(4) == 4
assert count_growth_pairs(5) == 6
assert count_growth_pairs(10) == 25
