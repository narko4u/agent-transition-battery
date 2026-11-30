import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert recursive_list_max_path([1, 2, 3]) == (3, [2])
assert recursive_list_max_path([[1, 9], [9, 2]]) == (9, [0, 1])
assert recursive_list_max_path([]) == (None, [])
assert recursive_list_max_path([[], [-5, [-10, -3]], []]) == (-3, [1, 1, 1])
assert recursive_list_max_path([[7], 7, [7]]) == (7, [0, 0])
assert recursive_list_max_path([[-1], [-2, [-3]], -4]) == (-1, [0, 0])
