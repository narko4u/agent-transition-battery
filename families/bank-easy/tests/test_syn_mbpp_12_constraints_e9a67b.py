import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert sort_matrix(None) == []
assert sort_matrix([]) == []
assert sort_matrix([[2, 2], [1, 0], [2, 2]]) == [[1, 0], [2, 2], [2, 2]]
assert sort_matrix([[3, -5], [-1, -1], [0, 0]]) == [[3, -5], [-1, -1], [0, 0]]
assert sort_matrix([[5], [-10], [0], [10]]) == [[-10], [0], [5], [10]]
assert sort_matrix([[i, -i] for i in range(1000)]) == [[i, -i] for i in range(1000)]
