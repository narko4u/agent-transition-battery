import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert slugify("Hello, World!") == "hello-world"
assert slugify("  --A__B??C  ") == "a-b-c"
assert slugify("!!!") == ""
assert slugify("") == ""
assert slugify("X1_Y2") == "x1-y2"
assert slugify("ÄÖÜ 123 café") == "123-caf"
