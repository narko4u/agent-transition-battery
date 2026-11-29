import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert list_to_float([["1", "2.5"], ["3", "4"]]) == [[1.0, 2.5], [3.0, 4.0]]
assert list_to_float([[1, 2], [3, 4]]) == [[1.0, 2.0], [3.0, 4.0]]
assert list_to_float([["0"], ["-1.5"]]) == [[0.0], [-1.5]]
assert list_to_float([[], ["7"]]) == [[], [7.0]]
assert list_to_float([["1e3", "2E-2"]]) == [[1000.0, 0.02]]
assert list_to_float([[" 3.14 "]]) == [[3.14]]
