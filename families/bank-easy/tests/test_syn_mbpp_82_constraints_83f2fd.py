import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert volume_sphere(None) == 0.0
assert volume_sphere([]) == 0.0
assert abs(volume_sphere(3) - 36 * 3.141592653589793) < 1e-9
assert abs(volume_sphere([1, 1]) - (8.0 / 3.0) * 3.141592653589793) < 1e-9
assert abs(volume_sphere([-2]) - (32.0 / 3.0) * 3.141592653589793) < 1e-9
assert abs(volume_sphere(1000) - (4.0 / 3.0) * 3.141592653589793 * 1000000000) < 1e-3
