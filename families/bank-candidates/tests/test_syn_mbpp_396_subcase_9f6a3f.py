import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert check_char_normalized("A...a") == True
assert check_char_normalized("  A  ") == True
assert check_char_normalized("abc") == False
assert check_char_normalized("  ") == False
assert check_char_normalized("x") == True
assert check_char_normalized(" Hello ") == False
