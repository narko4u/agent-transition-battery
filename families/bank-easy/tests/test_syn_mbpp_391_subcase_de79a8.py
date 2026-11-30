import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert lists_to_dict([], []) == {}
assert lists_to_dict(['a', 'b', 'c'], [1, 2, 3]) == {'a': 1, 'b': 2, 'c': 3}
assert lists_to_dict([1, 2], ['x', 'y']) == {1: 'x', 2: 'y'}
assert lists_to_dict(['a', 'a', 'b'], [1, 2, 3]) == {'a': 2, 'b': 3}
assert lists_to_dict(['x'], [None]) == {'x': None}
assert lists_to_dict([True, False], [0, 1]) == {True: 0, False: 1}
