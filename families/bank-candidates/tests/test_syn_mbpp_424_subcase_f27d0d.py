import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert extract_rear_from_string("abc") == "c"
assert extract_rear_from_string("a") == "a"
assert extract_rear_from_string("") == ""
assert extract_rear_from_string("hello world") == "d"
assert extract_rear_from_string("trailing ") == " "
assert extract_rear_from_string("café") == "é"
