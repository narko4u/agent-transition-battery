import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert subject_marks([]) == []
assert subject_marks([('a', 3)]) == [0]
assert subject_marks([('a', 3), ('b', 1), ('c', 2)]) == [1, 2, 0]
assert subject_marks([('a', 2), ('b', 2), ('c', 1)]) == [2, 0, 1]
assert subject_marks([('x', -1), ('y', 0), ('z', -1)]) == [0, 2, 1]
assert subject_marks([('math', 90), ('art', 85), ('chem', 90), ('bio', 70)]) == [3, 1, 0, 2]
