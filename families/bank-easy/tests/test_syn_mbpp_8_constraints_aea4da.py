import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert square_nums([]) == []
assert square_nums(None) == []
assert square_nums([2, 2, 3]) == [4, 4, 9]
assert square_nums([-1, -2, 3]) == [1, 4, 9]
assert square_nums([0, -5, 5, 0]) == [0, 25, 25, 0]
assert square_nums(list(range(1000))) == [i * i for i in range(1000)]
