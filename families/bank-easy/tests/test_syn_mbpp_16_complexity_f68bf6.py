import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert text_lowercase_underscore("abc_def") is True
assert text_lowercase_underscore("a_b") is True
assert text_lowercase_underscore("a_b_c") is True
assert text_lowercase_underscore("abc") is False
assert text_lowercase_underscore("abc_") is False
assert text_lowercase_underscore("a__b") is False
