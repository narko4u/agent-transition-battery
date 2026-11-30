import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert merge_intervals_groups([]) == ([], [])
assert merge_intervals_groups([[1,3],[2,6],[8,10]]) == ([[1,6],[8,10]], [[0,1],[2]])
assert merge_intervals_groups([[1,2],[2,3]]) == ([[1,3]], [[0,1]])
assert merge_intervals_groups([[5,7],[1,2],[3,4]]) == ([[1,2],[3,4],[5,7]], [[1],[2],[0]])
assert merge_intervals_groups([[1,10],[2,3],[4,5]]) == ([[1,10]], [[0,1,2]])
assert merge_intervals_groups([[1,1],[1,1],[2,2]]) == ([[1,1],[2,2]], [[0,1],[2]])
