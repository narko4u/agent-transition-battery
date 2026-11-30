import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert freq_count([]) == {}
assert freq_count(['a']) == {'a': (1, 0, 0)}
assert freq_count(['a', 'b', 'a']) == {'a': (2, 0, 2), 'b': (1, 1, 1)}
assert freq_count([5, 5, 5, 5]) == {5: (4, 0, 3)}
assert freq_count([2, 1, 2, 1, 2]) == {2: (3, 0, 4), 1: (2, 1, 3)}
assert freq_count([None, 'x', None, 'x', 'x']) == {None: (2, 0, 2), 'x': (3, 1, 4)}
