import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert concatenate_tuple((), ', ') == ''
assert concatenate_tuple(('a', 'b', 'c'), '-') == 'a-b-c'
assert concatenate_tuple(('a', None, 'b'), '-') == 'a-b'
assert concatenate_tuple(('a', ('b', 'c'), 'd'), '-') == 'a-b-c-d'
assert concatenate_tuple(('x', (1, 2), None, 'y'), '|') == 'x|1|2|y'
assert concatenate_tuple(('a', (), 'b'), '-') == 'a--b'
