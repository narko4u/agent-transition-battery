import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert subject_marks([]) == []
assert subject_marks([(1, 5)]) == [(1, 5)]
assert subject_marks([('a', 3), ('b', 1), ('c', 2)]) == [('b', 1), ('c', 2), ('a', 3)]
assert subject_marks([(1, 2), (2, 1), (3, 2), (4, 1)]) == [(2, 1), (4, 1), (1, 2), (3, 2)]
assert subject_marks([(5, 0), (4, -1), (3, 0)]) == [(4, -1), (5, 0), (3, 0)]
assert subject_marks([(10, 9), (20, 8), (30, 7), (40, 6)]) == [(40, 6), (30, 7), (20, 8), (10, 9)]
