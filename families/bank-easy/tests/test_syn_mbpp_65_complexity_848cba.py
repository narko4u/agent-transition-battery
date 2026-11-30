import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert recursive_list_sum([1, 2, 3]) == 6
assert recursive_list_sum([1, [2, [3, 4]], 5]) == 15
assert recursive_list_sum([]) == 0
assert recursive_list_sum([[], [[]], [1], [2, []]]) == 3
assert recursive_list_sum([[[[7]]], 8, [9, [10]]]) == 34
assert recursive_list_sum([-1, [2, [-3, 4]], 5]) == 7
