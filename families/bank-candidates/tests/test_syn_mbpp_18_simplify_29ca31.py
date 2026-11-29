import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert str_to_list("hello", "l") == "heo"
assert str_to_list("banana", "a") == "bnn"
assert str_to_list("abc", "z") == "abc"
assert str_to_list("", "a") == ""
assert str_to_list("aaaa", "a") == ""
assert str_to_list("Mississippi", "s") == "Miiippi"
