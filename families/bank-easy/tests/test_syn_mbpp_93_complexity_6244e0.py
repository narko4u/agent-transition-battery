import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert power(2, 10) == 1024
assert power(-3, 3) == -27
assert power(5, 0) == 1
assert power(2, -3) == 0.125
assert power(0, 5) == 0
assert power(1.5, 2) == 2.25
