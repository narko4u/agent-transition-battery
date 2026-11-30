import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert test_duplicate(None) == False
assert test_duplicate([]) == False
assert test_duplicate([1, 2, 3]) == False
assert test_duplicate([1, 2, 1]) == True
assert test_duplicate([-5, 0, -5, 10]) == True
assert test_duplicate(list(range(10000))) == False
