import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert similar_elements([1,2,3], [2,3,4]) == [2,3]
assert similar_elements([], [1,2,3]) == []
assert similar_elements(None, [1,2]) == []
assert similar_elements([1,1,2,2,3], [2,2,3,3,4]) == [2,3]
assert similar_elements([-3,-1,0,2], [-1,0,4]) == [-1,0]
assert similar_elements(list(range(10000)), list(range(5000, 15000))) == list(range(5000,10000))
