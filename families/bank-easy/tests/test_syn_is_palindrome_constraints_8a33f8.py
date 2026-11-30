import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_palindrome("") == True
assert is_palindrome(None) == True
assert is_palindrome("A bba!") == True
assert is_palindrome(-121) == True
assert is_palindrome(-123) == False
assert is_palindrome("a"*100000 + "b" + "a"*100000) == True
