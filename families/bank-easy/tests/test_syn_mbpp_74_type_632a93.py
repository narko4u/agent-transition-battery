import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_samepatterns([1, 2, 1, 2], ['a', 'b', 'a', 'b']) == -1
assert is_samepatterns([1, 1, 2], ['a', 'b', 'b']) == 1
assert is_samepatterns([1, 2, 2], ['a', 'a', 'b']) == 1
assert is_samepatterns([1, 2, 3], ['a', 'b']) == 2
assert is_samepatterns(['x', 'y', 'x'], ['red', 'blue', 'green']) == 2
assert is_samepatterns([], []) == -1
