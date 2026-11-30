import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert ascii_mod_value("") == 0
assert ascii_mod_value("A") == 13
assert ascii_mod_value("AB") == 1
assert ascii_mod_value("abc") == 8
assert ascii_mod_value("Hello") == 6
assert ascii_mod_value("Python") == 18
