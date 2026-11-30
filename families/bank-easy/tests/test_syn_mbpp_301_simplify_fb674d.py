import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert dict_depth({"a": 1}) == 1
assert dict_depth({"a": {"b": 2}}) == 2
assert dict_depth({"a": {"b": {"c": 3}}}) == 3
assert dict_depth({"a": 1, "b": 2}) == 1
assert dict_depth({"x": {"y": 1}, "z": 2}) == 2
assert dict_depth({"a": {"b": {"c": 1}, "d": 2}, "e": 3}) == 3
