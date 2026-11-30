import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert frequency_lists([]) == {}
assert frequency_lists(None) == {}
assert frequency_lists([[1, 1, 2], [2, 3, 3]]) == {1: 2, 2: 2, 3: 2}
assert frequency_lists([[], [None, None], [-1, -1, 0]]) == {None: 2, -1: 2, 0: 1}
assert frequency_lists([['a', 'a'], ['a']]) == {'a': 3}
assert frequency_lists([[i % 10 for i in range(10000)]]) == {i: 1000 for i in range(10)}
