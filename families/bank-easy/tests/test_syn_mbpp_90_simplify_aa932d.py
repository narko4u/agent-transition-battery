import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert len_log(["a", "bb", "ccc"]) == 3
assert len_log(["hello", "hi", "hey"]) == 5
assert len_log(["one"]) == 3
assert len_log(["same", "size", "four"]) == 4
assert len_log(["x", "yy", "zzz", "wwww"]) == 4
assert len_log(["Python", "is", "fun"]) == 6
