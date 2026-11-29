import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert colon_tuplex((1, 2, 3, 4), 0, 1) == (1,)
assert colon_tuplex((1, 2, 3, 4), 2, 4) == (3, 4)
assert colon_tuplex((1, 2, 3, 4), 1, 3) == (2, 3)
assert colon_tuplex((1, 2, 3), 0, 3) == (1, 2, 3)
assert colon_tuplex((1, 2, 3), 1, 1) == ()
assert colon_tuplex((), 0, 0) == ()
