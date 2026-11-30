import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert subject_marks([]) == []
assert subject_marks(None) == []
assert subject_marks([('a', 2), ('b', 1), ('c', 2), ('d', 1)]) == [('b', 1), ('d', 1), ('a', 2), ('c', 2)]
assert subject_marks([('x', -5), ('y', 0), ('z', -10)]) == [('z', -10), ('x', -5), ('y', 0)]
assert subject_marks([('q', -1), ('r', 3), ('s', -1), ('t', 3)]) == [('q', -1), ('s', -1), ('r', 3), ('t', 3)]
assert subject_marks([(i, -i) for i in range(1000)]) == [(i, -i) for i in range(999, -1, -1)]
