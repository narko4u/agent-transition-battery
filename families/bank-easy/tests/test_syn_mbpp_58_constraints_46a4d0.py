import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert opposite_signs(-5, 10) is True
assert opposite_signs(10**100, -(10**100)) is True
assert opposite_signs(-7, -7) is False
assert opposite_signs(0, 0) is False
assert opposite_signs() is False
assert opposite_signs(None, -3) is False
