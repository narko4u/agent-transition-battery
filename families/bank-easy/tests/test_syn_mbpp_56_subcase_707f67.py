import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert reverse_number(0) == 0
assert reverse_number(7) == 7
assert reverse_number(120) == 21
assert reverse_number(1000) == 1
assert reverse_number(12345) == 54321
assert reverse_number(908070) == 70809
