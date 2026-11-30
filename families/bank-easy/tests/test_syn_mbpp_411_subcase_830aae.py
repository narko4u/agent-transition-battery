import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert snake_to_pascal("") == ""
assert snake_to_pascal("foo_bar") == "FooBar"
assert snake_to_pascal("__foo__bar__") == "FooBar"
assert snake_to_pascal("FOO_BAR") == "FooBar"
assert snake_to_pascal("a1_b2") == "A1B2"
assert snake_to_pascal("_x_") == "X"
