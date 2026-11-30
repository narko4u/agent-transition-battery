import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert square_nums_in_place(a := [1, 2, 3]) is a and a == [1, 4, 9]
assert square_nums_in_place(b := []) is b and b == []
assert square_nums_in_place(c := [-3, -1, 0, 4]) == [9, 1, 0, 16]
assert square_nums_in_place(d := [5]) is d and d == [25]
assert square_nums_in_place(e := [10, -10]) == [100, 100]
assert square_nums_in_place(f := [0, 0, 7]) == [0, 0, 49]
