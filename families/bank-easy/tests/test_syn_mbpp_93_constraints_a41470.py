import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert power([]) == []
assert power(None) == []
assert power([(2, 3), (2, 3)]) == [8, 8]
assert power([(-2, 3), (-2, -2)]) == [-8, 0.25]
assert power([(10, 100)]) == [10 ** 100]
assert power([(2, None), None, (None, 3), (5, 0)]) == [1]
