import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert heap_queue_largest([], 3) == []
assert heap_queue_largest(None, 2) == []
assert heap_queue_largest([5, 1, 5, 3, 5], 3) == [5, 5, 5]
assert heap_queue_largest([-10, -2, -5, -2, -7], 4) == [-2, -2, -5, -7]
assert heap_queue_largest([4, 1, 9, 2], 10) == [9, 4, 2, 1]
assert heap_queue_largest(list(range(10000)), 5) == [9999, 9998, 9997, 9996, 9995]
