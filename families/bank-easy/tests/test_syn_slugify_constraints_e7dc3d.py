import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert slugify("") == ""
assert slugify(None) == ""
assert slugify(-42) == "42"
assert slugify("A---A") == "a-a"
assert slugify("  Hello, World!  ") == "hello-world"
assert slugify("x" * 10000) == "x" * 10000
