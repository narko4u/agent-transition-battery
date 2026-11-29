import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert group_tuples([]) == {}
assert group_tuples([(1, 'a')]) == {1: 1}
assert group_tuples([(1, 'a'), (1, 'b'), (2, 'c')]) == {1: 2, 2: 1}
assert group_tuples([('x', 1), ('y', 2), ('x', 3)]) == {'x': 2, 'y': 1}
assert group_tuples([(5,), (5,), (5,)]) == {5: 3}
assert group_tuples([(0, 'a'), (1, 'b'), (0, 'c'), (1, 'd'), (0, 'e')]) == {0: 3, 1: 2}
