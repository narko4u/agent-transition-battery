import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert heap_queue_largest([1, 2, 3, 4, 5], 3) == [5, 4, 3]
assert heap_queue_largest([5, 1, 5, 2, 5, 3], 3) == [5, 5, 5]
assert heap_queue_largest([-4, -1, -7, -3], 2) == [-1, -3]
assert heap_queue_largest([42], 1) == [42]
assert heap_queue_largest([9, 8, 7], 0) == []
assert heap_queue_largest([3, 1, 4, 1, 5, 9, 2, 6], 4) == [9, 6, 5, 4]
