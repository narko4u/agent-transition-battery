import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert tetrahedral_number(0) == 0
assert tetrahedral_number(1) == 1
assert tetrahedral_number(2) == 4
assert tetrahedral_number(3) == 10
assert tetrahedral_number(5) == 35
assert tetrahedral_number(10) == 220
