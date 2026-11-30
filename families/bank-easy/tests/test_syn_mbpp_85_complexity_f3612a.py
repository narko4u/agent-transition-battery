import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert abs(surfacearea_sphere(0) - 0.0) < 1e-9
assert abs(surfacearea_sphere(0.5) - 3.141592653589793) < 1e-6
assert abs(surfacearea_sphere(1) - 12.566370614359172) < 1e-6
assert abs(surfacearea_sphere(2) - 50.26548245743669) < 1e-6
assert abs(surfacearea_sphere(3) - 113.09733552923255) < 1e-6
assert abs(surfacearea_sphere(10) - 1256.6370614359173) < 1e-5
