import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert dedupe([]) == []
assert dedupe([None, None, 0, None, "x"]) == [None, 0, "x"]
assert dedupe([-1, -1, -2, 3, -2, 0, 3]) == [-1, -2, 3, 0]
assert dedupe([[1], [1], [2], [1, 2], [2], [1]]) == [[1], [2], [1, 2]]
assert dedupe([None, [None], [None], None, [], []]) == [None, [None], []]
assert dedupe(list(range(1000)) + list(range(500)) + [999]) == list(range(1000))
