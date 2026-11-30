import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert slugify_with_starts("Hello, World!") == ("hello-world", [0, 7])
assert slugify_with_starts("  --Hello__World--  ") == ("hello-world", [4, 11])
assert slugify_with_starts("") == ("", [])
assert slugify_with_starts("!!!___") == ("", [])
assert slugify_with_starts("abc123DEF") == ("abc123def", [0])
assert slugify_with_starts("café au lait") == ("caf-au-lait", [0, 5, 8])
