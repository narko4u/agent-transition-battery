import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert comb_sort([]) == ([], [])
assert comb_sort([3, 1, 2]) == ([1, 2, 3], [1, 2, 0])
assert comb_sort([2, 2, 2]) == ([2, 2, 2], [0, 1, 2])
assert comb_sort([5, -1, 5, 0]) == ([-1, 0, 5, 5], [1, 3, 0, 2])
assert comb_sort(['b', 'a', 'c']) == (['a', 'b', 'c'], [1, 0, 2])
assert comb_sort([10, 9, 8, 7, 6, 5]) == ([5, 6, 7, 8, 9, 10], [5, 4, 3, 2, 1, 0])
