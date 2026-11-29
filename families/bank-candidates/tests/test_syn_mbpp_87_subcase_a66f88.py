import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert merge_dictionaries_two({}, {}) == {}
assert merge_dictionaries_two({'a': 1}, {}) == {'a': 1}
assert merge_dictionaries_two({}, {'b': 2}) == {'b': 2}
assert merge_dictionaries_two({'a': 1}, {'b': 2}) == {'a': 1, 'b': 2}
assert merge_dictionaries_two({'a': 1}, {'a': 2}) == {'a': 2}
assert merge_dictionaries_two({'a': 1, 'b': 2}, {'b': 3, 'c': 4}) == {'a': 1, 'b': 3, 'c': 4}
