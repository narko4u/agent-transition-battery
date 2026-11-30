import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert octagonal_count(0) == 0
assert octagonal_count(1) == 1
assert octagonal_count(7) == 1
assert octagonal_count(8) == 2
assert octagonal_count(20) == 2
assert octagonal_count(21) == 3
