import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_samepatterns([], []) is True
assert is_samepatterns(None, [1]) is False
assert is_samepatterns([1, 1, 2], ['a', 'a', 'b']) is True
assert is_samepatterns([-1, -1, -2], ['a', 'b', 'b']) is False
assert is_samepatterns([-1, 2, -1], ['x', 'y', 'x']) is True
assert is_samepatterns(list(range(1000)), list(range(1000))) is True
