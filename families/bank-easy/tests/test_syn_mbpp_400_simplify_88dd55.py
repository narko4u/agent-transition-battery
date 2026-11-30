import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert extract_freq([]) == 0
assert extract_freq([7]) == 1
assert extract_freq([4, 4, 4]) == 1
assert extract_freq([1, 2, 3]) == 3
assert extract_freq([5, 3, 5, 2, 3]) == 3
assert extract_freq([-2, -2, 0, 1, 1, 1]) == 3
