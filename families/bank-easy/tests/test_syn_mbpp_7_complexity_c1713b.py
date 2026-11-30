import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_char_long('This is a test of words') == ['This', 'test', 'words']
assert find_char_long('abc abcd abcde') == ['abcd', 'abcde']
assert find_char_long('hello, world! Python3 rocks') == ['hello', 'world', 'Python', 'rocks']
assert find_char_long('') == []
assert find_char_long('a bb ccc dddd') == ['dddd']
assert find_char_long('___ abcd___efgh') == ['abcd', 'efgh']
