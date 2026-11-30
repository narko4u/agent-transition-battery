import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert frequency_lists([[1, 2], [2, 3, 1]]) == {1: 2, 2: 2, 3: 1}
assert frequency_lists([]) == {}
assert frequency_lists([[]]) == {}
assert frequency_lists([['a'], ['a', 'b'], ['b', 'a']]) == {'a': 3, 'b': 2}
assert frequency_lists([[1, [2, 1]], [3, [2, [1]]]]) == {1: 3, 2: 2, 3: 1}
assert frequency_lists([[[True]], [False, [True, False]]]) == {True: 2, False: 2}
