import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert concatenate_tuple(("a", "b", "c"), "-") == "a-b-c"
assert concatenate_tuple((), "-") == ""
assert concatenate_tuple(("hello",), ",") == "hello"
assert concatenate_tuple(("x", "y"), "") == "xy"
assert concatenate_tuple(("one", "two", "three"), "::") == "one::two::three"
assert concatenate_tuple(("", "a", ""), ",") == ",a,"
