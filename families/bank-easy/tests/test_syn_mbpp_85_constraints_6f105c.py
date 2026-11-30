import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert surfacearea_sphere(None) == 0.0
assert surfacearea_sphere([]) == 0.0
assert abs(surfacearea_sphere([1]) - 12.566370614359172) < 1e-9
assert abs(surfacearea_sphere([2, 2]) - 100.53096491487338) < 1e-9
assert abs(surfacearea_sphere([-1, 3, 3, 0]) - 226.1946710584651) < 1e-9
assert abs(surfacearea_sphere([1000000, 1000000]) - 8 * 3.141592653589793 * 10**12) < 1.0
