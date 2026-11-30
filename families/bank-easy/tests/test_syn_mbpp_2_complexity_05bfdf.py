import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert similar_elements([1, 2, 3, 2, 4], [2, 4, 4, 5]) == [2, 4]
assert similar_elements([], [1, 2]) == []
assert similar_elements([1, 1, 1], [1]) == [1]
assert similar_elements([3, 1, 2], [2, 3, 1]) == [3, 1, 2]
assert similar_elements([1, 2, 3], [4, 5, 6]) == []
assert similar_elements(['a', 2, 'b'], [2, 'c', 'a']) == ['a', 2]
