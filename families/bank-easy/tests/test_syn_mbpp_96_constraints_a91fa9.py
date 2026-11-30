import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert divisor(None) is None
assert divisor([]) == []
assert divisor(-36) == 9
assert divisor([6, 6, -12, None]) == [4, 4, 6, 0]
assert divisor((0, -1, 1)) == [0, 1, 1]
assert divisor(10 ** 12) == 169
