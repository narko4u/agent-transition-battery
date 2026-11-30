import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert volume_sphere(0) == (0.0, 0.0)
assert volume_sphere(-2) == (0.0, 0.0)
assert round(volume_sphere(1)[0], 12) == round(4 / 3 * 3.141592653589793, 12)
assert round(volume_sphere(1)[1], 12) == round(4 * 3.141592653589793, 12)
assert round(volume_sphere(2)[0], 12) == round(4 / 3 * 3.141592653589793 * 8, 12)
assert round(volume_sphere(0.5)[1], 12) == round(4 * 3.141592653589793 * 0.25, 12)
