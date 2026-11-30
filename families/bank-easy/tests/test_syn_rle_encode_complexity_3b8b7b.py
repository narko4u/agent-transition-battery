import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rle_encode("") == ""
assert rle_encode("a") == "a1"
assert rle_encode("aaabb") == "a3b2"
assert rle_encode("abcc") == "a1b1c2"
assert rle_encode("aaaaaaaaaa") == "a10"
assert rle_encode("aabbaa") == "a2b2a2"
