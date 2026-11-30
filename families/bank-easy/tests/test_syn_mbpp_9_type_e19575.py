import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rotation_summary('abc') == (3, 1)
assert rotation_summary('aaaa') == (1, 4)
assert rotation_summary('abab') == (2, 2)
assert rotation_summary('abcabc') == (3, 2)
assert rotation_summary('ababab') == (2, 3)
assert rotation_summary('aabaab') == (3, 2)
