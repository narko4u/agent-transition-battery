import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_equal_tuple((), ()) is True
assert find_equal_tuple((1,), (2,)) is True
assert find_equal_tuple((1,), ()) is False
assert find_equal_tuple((1, 2), (3, 4)) is True
assert find_equal_tuple((1, 2), (3,)) is False
assert find_equal_tuple((1, 2, 3), (4, 5, 6)) is True
