import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_substring_indices('aaaa', 'aa') == [0, 1, 2]
assert find_substring_indices('Hello', 'LL') == [2]
assert find_substring_indices('Abcabc', 'ABC') == [0, 3]
assert find_substring_indices('banana', 'ana') == [1, 3]
assert find_substring_indices('abc', '') == []
assert find_substring_indices('abc', 'abcd') == []
