import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert merge_dictionaries_three({}, {}, {}) == {}
assert merge_dictionaries_three({'a': 1}, {}, {}) == {'a': 1}
assert merge_dictionaries_three({}, {'b': 2}, {}) == {'b': 2}
assert merge_dictionaries_three({}, {}, {'c': 3}) == {'c': 3}
assert merge_dictionaries_three({'a': 1}, {'b': 2}, {'c': 3}) == {'a': 1, 'b': 2, 'c': 3}
assert merge_dictionaries_three({'x': 10, 'y': 20}, {'z': 30}, {'w': 40}) == {'x': 10, 'y': 20, 'z': 30, 'w': 40}
