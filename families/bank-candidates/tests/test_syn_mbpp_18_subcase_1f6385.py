import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert str_to_list("hello", "l") == ["h", "e", "o"]
assert str_to_list("banana", "a") == ["b", "n", "n"]
assert str_to_list("", "x") == []
assert str_to_list("aaaa", "a") == []
assert str_to_list("abc", "z") == ["a", "b", "c"]
assert str_to_list("Mississippi", "s") == ["M", "i", "i", "i", "p", "p", "i"]
