import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert sort_matrix([[3, 1], [1, 1], [2, 2]]) == [[1, 1], [3, 1], [2, 2]]
assert sort_matrix([[5], [1, 2], [0, 0, 0], [-1, 0]]) == [[-1, 0], [0, 0, 0], [1, 2], [5]]
assert sort_matrix([]) == []
assert sort_matrix([[]]) == [[]]
assert sort_matrix([[1, -1], [2, -2], [3, -3]]) == [[1, -1], [2, -2], [3, -3]]
assert sort_matrix([[4, 1], [2], [1, 1, 1], [3, 0]]) == [[2], [1, 1, 1], [3, 0], [4, 1]]
