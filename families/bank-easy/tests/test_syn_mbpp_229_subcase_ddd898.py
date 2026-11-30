import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert (lambda a: stable_negative_partition(a) == 0 and a == [])([])
assert (lambda a: stable_negative_partition(a) == 0 and a == [0, 2, 5])([0, 2, 5])
assert (lambda a: stable_negative_partition(a) == 3 and a == [-1, -3, -2])([-1, -3, -2])
assert (lambda a: stable_negative_partition(a) == 2 and a == [-2, -4, 1, 3])([1, -2, 3, -4])
assert (lambda a: stable_negative_partition(a) == 2 and a == [-5, -1, 0, 2, 7])([0, -5, 2, -1, 7])
assert (lambda a: stable_negative_partition(a) == 3 and a == [-1, -2, -3, 4, 5])([4, -1, 5, -2, -3])
