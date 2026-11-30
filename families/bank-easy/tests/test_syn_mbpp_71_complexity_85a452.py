import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert comb_sort([]) == []
assert comb_sort([7]) == [7]
assert comb_sort([3, 1, 2]) == [1, 2, 3]
assert comb_sort([5, -1, 5, 0, 5]) == [-1, 0, 5, 5, 5]
assert comb_sort([9, 8, 7, 6, 5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
assert (a := [4, 2, 3, 1]) == [4, 2, 3, 1] and comb_sort(a) is a and a == [1, 2, 3, 4]
