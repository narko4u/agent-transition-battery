import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert volume_sphere(0) == 0
assert abs(volume_sphere(1) - 4.1887902047863905) < 1e-12
assert abs(volume_sphere(2) - 33.510321638291124) < 1e-12
assert abs(volume_sphere(0.5) - 0.5235987755982988) < 1e-12
assert abs(volume_sphere(10) - 4188.790204786391) < 1e-9
assert abs(volume_sphere(3) - 113.09733552923254) < 1e-12
