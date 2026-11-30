import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert bell_number(0) == 1
assert bell_number(1) == 1
assert bell_number(2) == 2
assert bell_number(3) == 5
assert bell_number(10) == 115975
assert bell_number(15) == 1382958545
