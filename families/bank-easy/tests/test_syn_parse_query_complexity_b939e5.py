import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert parse_query_single('') == {}
assert parse_query_single('a=1&b=2&a=3') == {'a': '3', 'b': '2'}
assert parse_query_single('name=Jane+Doe&city=New+York') == {'name': 'Jane Doe', 'city': 'New York'}
assert parse_query_single('flag&empty=&x=1') == {'flag': '', 'empty': '', 'x': '1'}
assert parse_query_single('a=b=c&d=') == {'a': 'b=c', 'd': ''}
assert parse_query_single('a+b=c+d&a+b=e+f') == {'a b': 'e f'}
