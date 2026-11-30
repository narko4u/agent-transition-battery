import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_octagonal(1) == 1
assert is_octagonal(2) == 8
assert is_octagonal(3) == 21
assert is_octagonal(4) == 40
assert is_octagonal(5) == 65
assert is_octagonal(10) == 280
