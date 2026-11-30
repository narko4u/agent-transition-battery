import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert word_len("") is False
assert word_len(None) is False
assert word_len("aabb") is False
assert word_len("aab") is True
assert word_len(-123) is False
assert word_len("x" * 1000001) is True
