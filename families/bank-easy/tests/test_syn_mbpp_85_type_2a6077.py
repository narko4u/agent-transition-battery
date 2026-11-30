import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert surfacearea_sphere(0) == (0.0, 0)
assert surfacearea_sphere(1)[1] == 2
assert round(surfacearea_sphere(1)[0], 12) == round(4 * 3.141592653589793, 12)
assert surfacearea_sphere(2)[1] == 4
assert round(surfacearea_sphere(2)[0], 12) == round(16 * 3.141592653589793, 12)
assert round(surfacearea_sphere(2.5)[0], 12) == round(4 * 3.141592653589793 * 2.5 * 2.5, 12)
