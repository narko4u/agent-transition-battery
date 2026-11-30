import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert first_column(()) == ()
assert first_column(((1, 2), (3, 4))) == (1, 3)
assert first_column((('a',), ('b', 'c'))) == ('a', 'b')
assert first_column(((0,), (-1,))) == (0, -1)
assert first_column(((True, False), (False, True))) == (True, False)
assert first_column(((9, 8), (7, 6), (5, 4))) == (9, 7, 5)
