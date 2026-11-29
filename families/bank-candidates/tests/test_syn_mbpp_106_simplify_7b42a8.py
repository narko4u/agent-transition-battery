import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert add_lists((1, 2), [3, 4]) == (1, 2, 3, 4)
assert add_lists((), [1]) == (1,)
assert add_lists(('a',), []) == ('a',)
assert add_lists((1,), ['x', 2]) == (1, 'x', 2)
assert add_lists((True,), [False]) == (True, False)
assert add_lists((1, 2, 3), [4, 5, 6]) == (1, 2, 3, 4, 5, 6)
