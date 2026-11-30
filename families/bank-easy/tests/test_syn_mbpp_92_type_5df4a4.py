import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_undulating(1212) == (True, (1, 2))
assert is_undulating(909) == (True, (9, 0))
assert is_undulating(212) == (True, (2, 1))
assert is_undulating(123) == (False, None)
assert is_undulating(111) == (False, None)
assert is_undulating(12) == (False, None)
