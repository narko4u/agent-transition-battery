import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert check_char("a") == True
assert check_char("aba") == True
assert check_char("abca") == True
assert check_char("abc") == False
assert check_char("HelloH") == True
assert check_char("hello") == False
