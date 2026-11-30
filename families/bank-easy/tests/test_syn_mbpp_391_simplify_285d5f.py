import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert convert_list_dictionary(["a", "b"], [1, 2]) == {"a": {"value": 1}, "b": {"value": 2}}
assert convert_list_dictionary([], []) == {}
assert convert_list_dictionary(["x"], ["y"]) == {"x": {"value": "y"}}
assert convert_list_dictionary([1, 2, 3], [True, False, None]) == {1: {"value": True}, 2: {"value": False}, 3: {"value": None}}
assert convert_list_dictionary(["red", "blue"], [(255, 0, 0), (0, 0, 255)]) == {"red": {"value": (255, 0, 0)}, "blue": {"value": (0, 0, 255)}}
assert convert_list_dictionary(["a", "b", "c"], [10, 20, 30]) == {"a": {"value": 10}, "b": {"value": 20}, "c": {"value": 30}}
