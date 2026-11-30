import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert area_polygon(4, 6, 3) == 36.0
assert area_polygon(5, 10, 4) == 100.0
assert area_polygon(3, 8, 2) == 24.0
assert area_polygon(8, 1, 0.5) == 2.0
assert area_polygon(10, 2, 1) == 10.0
assert area_polygon(6, 5, 2) == 30.0
