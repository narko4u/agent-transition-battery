import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert abs(regular_polygon_sector_area(1, 4) - 0.25) < 1e-12
assert abs(regular_polygon_sector_area(2, 4) - 1.0) < 1e-12
assert abs(regular_polygon_sector_area(1, 3) - 0.14433756729740643) < 1e-12
assert abs(regular_polygon_sector_area(2, 6) - 1.7320508075688772) < 1e-12
assert abs(regular_polygon_sector_area(1, 8) - 0.6035533905932737) < 1e-12
assert abs(regular_polygon_sector_area(2, 5) - 1.3763819204711736) < 1e-12
