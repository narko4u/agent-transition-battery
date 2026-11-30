import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_undulating(121) is True
assert is_undulating(2121) is True
assert is_undulating(101) is True
assert is_undulating(123) is False
assert is_undulating(1221) is False
assert is_undulating(12) is False
