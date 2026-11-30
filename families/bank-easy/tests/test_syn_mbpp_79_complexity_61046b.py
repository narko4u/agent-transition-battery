import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert word_len("") is False
assert word_len("a") is True
assert word_len("ab") is False
assert word_len("abc") is True
assert word_len("hello") is True
assert word_len("worlds") is False
