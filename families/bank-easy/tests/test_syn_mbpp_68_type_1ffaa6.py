import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert monotonic_report([1, 2, 3]) == ("increasing", 0)
assert monotonic_report([3, 2, 1]) == ("decreasing", 0)
assert monotonic_report([5, 5, 5]) == ("constant", 0)
assert monotonic_report([1, 2, 2, 1, 3]) == ("increasing", 1)
assert monotonic_report([4, 4, 3, 5, 6]) == ("decreasing", 2)
assert monotonic_report([]) == ("constant", 0)
