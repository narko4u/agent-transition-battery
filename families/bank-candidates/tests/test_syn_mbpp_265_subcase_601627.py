import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert split_pairs([]) == []
assert split_pairs([1]) == [[1]]
assert split_pairs([1, 2]) == [[1, 2]]
assert split_pairs([1, 2, 3]) == [[1, 2], [3]]
assert split_pairs(['a', 'b', 'c', 'd']) == [['a', 'b'], ['c', 'd']]
assert split_pairs([None, False, 0]) == [[None, False], [0]]
