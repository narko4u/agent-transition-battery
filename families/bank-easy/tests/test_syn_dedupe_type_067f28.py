import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert dedupe_indices([]) == []
assert dedupe_indices(['a', 'b', 'a', 'c', 'b']) == [0, 1, 3]
assert dedupe_indices([[1], [1], [2], [1]]) == [0, 2]
assert dedupe_indices([{'x': 1}, {'x': 1}, {'x': 2}]) == [0, 2]
assert dedupe_indices([0, False, 1, True, 0]) == [0, 2]
assert dedupe_indices([None, None, [], [], None]) == [0, 2]
