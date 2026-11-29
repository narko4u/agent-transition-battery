import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert maximize_elements((1, 2, 3), (3, 1, 2)) == (3, 2, 3)
assert maximize_elements((5, 5), (5, 5)) == (5, 5)
assert maximize_elements((-1, -2), (-3, -4)) == (-1, -2)
assert maximize_elements((0, 10), (5, 3)) == (5, 10)
assert maximize_elements((), ()) == ()
assert maximize_elements((2.5, 7.1), (2.4, 8.0)) == (2.5, 8.0)
