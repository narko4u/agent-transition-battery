import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_undulating("") is False
assert is_undulating(None) is False
assert is_undulating(111) is False
assert is_undulating(-121) is True
assert is_undulating("1212121212121212121212121") is True
assert is_undulating("1234567890123456789012345") is False
