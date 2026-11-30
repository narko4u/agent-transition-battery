import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert check_occurences([]) == {}
assert check_occurences(["a"]) == {"a": 1}
assert check_occurences(["a", "b", "a"]) == {"a": 2, "b": 1}
assert check_occurences(["x", "x", "x"]) == {"x": 3}
assert check_occurences(["red", "blue", "red", "green", "blue", "red"]) == {"red": 3, "blue": 2, "green": 1}
assert check_occurences(["", "a", ""]) == {"": 2, "a": 1}
