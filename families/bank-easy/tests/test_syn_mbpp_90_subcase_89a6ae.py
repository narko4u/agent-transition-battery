import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert len_log("") == 0
assert len_log("a") == 1
assert len_log("Hello world") == 5
assert len_log("Hi, there!") == 5
assert len_log("abc123defg") == 4
assert len_log("a1b22c333dddd") == 4
