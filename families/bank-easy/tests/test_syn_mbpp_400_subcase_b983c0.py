import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert repeated_tuples([]) == []
assert repeated_tuples([(1, 2)]) == []
assert repeated_tuples([(1, 2), (1, 2)]) == [(1, 2)]
assert repeated_tuples([(1, 2), (3,), (1, 2), (3,), (4,)]) == [(1, 2), (3,)]
assert repeated_tuples([(1, 2), (2, 1), (1, 2), (2, 1), (1, 2)]) == [(1, 2), (2, 1)]
assert repeated_tuples([(), (), (0,), (0,), (0,)]) == [(), (0,)]
