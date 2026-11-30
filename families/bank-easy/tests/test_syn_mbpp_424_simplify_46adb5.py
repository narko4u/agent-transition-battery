import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert extract_initial(("apple", "banana")) == ("a", "b")
assert extract_initial(("cat",)) == ("c",)
assert extract_initial(()) == ()
assert extract_initial(("hello", "world", "!")) == ("h", "w", "!")
assert extract_initial(("x", "yz")) == ("x", "y")
assert extract_initial(("Python", "Java")) == ("P", "J")
