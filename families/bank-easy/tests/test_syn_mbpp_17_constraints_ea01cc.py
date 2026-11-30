import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert square_perimeter(3) == 12
assert square_perimeter(None) == 0
assert square_perimeter([]) == 0
assert square_perimeter([2, 2, 5]) == 36
assert square_perimeter([4, -1, 2]) == 24
assert square_perimeter(10**12) == 4000000000000
