import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert count_first_elements([]) == {}
assert count_first_elements([(1, 'a')]) == {1: 1}
assert count_first_elements([(1, 'a'), (2, 'b'), (1, 'c')]) == {1: 2, 2: 1}
assert count_first_elements([('x',), ('y',), ('x',), ('x',)]) == {'x': 3, 'y': 1}
assert count_first_elements([('a', 1), ('b', 2), ('a', 3), ('c', 4), ('b', 5)]) == {'a': 2, 'b': 2, 'c': 1}
assert count_first_elements([(0, 'zero'), ('0', 'str'), (0, 'again')]) == {0: 2, '0': 1}
