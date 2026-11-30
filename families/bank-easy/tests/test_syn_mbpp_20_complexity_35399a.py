import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_woodall(1) is True
assert is_woodall(7) is True
assert is_woodall(23) is True
assert is_woodall(63) is True
assert is_woodall(0) is False
assert is_woodall(15) is False
