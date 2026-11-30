import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert word_len("a") == 0
assert word_len("abc") == 1
assert word_len("abcde") == 2
assert word_len("") == -1
assert word_len("ab") == -1
assert word_len("abcdef") == -1
