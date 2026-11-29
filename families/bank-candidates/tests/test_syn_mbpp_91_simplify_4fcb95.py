import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_substring('a', ['a', 'b']) == True
assert find_substring('a', ['ab', 'ba']) == False
assert find_substring('', ['', 'x']) == True
assert find_substring('x', []) == False
assert find_substring('cat', ['dog', 'cat', 'cater']) == True
assert find_substring('cat', ['cater', 'concatenate']) == False
