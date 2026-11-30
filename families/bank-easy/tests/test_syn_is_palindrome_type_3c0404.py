import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert first_mismatch("") == (-1, -1)
assert first_mismatch("A man, a plan, a canal: Panama") == (-1, -1)
assert first_mismatch("aB, cA") == (1, 4)
assert first_mismatch("abc") == (0, 2)
assert first_mismatch("x") == (-1, -1)
assert first_mismatch("12-21") == (-1, -1)
