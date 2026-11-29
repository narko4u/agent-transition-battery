import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert list_to_tuple([]) == ()
assert list_to_tuple(['a']) == ('a',)
assert list_to_tuple(['a', 'b']) == ('a', 'b')
assert list_to_tuple(['x', 'y', 'z']) == ('x', 'y', 'z')
assert list_to_tuple([' ']) == (' ',)
assert list_to_tuple(['1', '2', '3']) == ('1', '2', '3')
