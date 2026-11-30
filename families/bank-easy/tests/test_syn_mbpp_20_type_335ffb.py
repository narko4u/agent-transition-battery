import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert woodall_index(1) == 1
assert woodall_index(7) == 2
assert woodall_index(23) == 3
assert woodall_index(63) == 4
assert woodall_index(159) == 5
assert woodall_index(100) == -1
