import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert square_metrics(3) == (12, 9, 4.24)
assert square_metrics(0) == (0, 0, 0.0)
assert square_metrics(1.5) == (6.0, 2.25, 2.12)
assert square_metrics(-2) == (0, 0, 0.0)
assert square_metrics(10) == (40, 100, 14.14)
assert square_metrics(2.5) == (10.0, 6.25, 3.54)
