import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert test_duplicate([1, 2, 3, 4]) == False
assert test_duplicate([2, 1, 2]) == True
assert test_duplicate([1, 1, 3]) == True
assert test_duplicate([4, 3, 2, 1]) == False
assert test_duplicate([5, 1, 2, 3, 5, 4]) == True
assert test_duplicate([6, 5, 4, 3, 2, 1]) == False
