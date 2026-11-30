import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert index_minimum([(10, 5), (20, 3), (30, 4)]) == 20
assert index_minimum([(1, 2), (3, 2), (0, 1)]) == 0
assert index_minimum([(7, 1)]) == 7
assert index_minimum([(5, 5), (6, 4), (7, 4), (8, 6)]) == 6
assert index_minimum([(-1, 3), (2, -5), (9, -5)]) == 2
assert index_minimum([(100, 0), (200, 0), (300, -1)]) == 300
