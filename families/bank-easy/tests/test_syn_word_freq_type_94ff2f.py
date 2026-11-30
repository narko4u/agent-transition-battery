import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert word_ranks('Hello, hello! World.', 2) == {'hello': 1, 'world': 2}
assert word_ranks('b a b a c', 3) == {'a': 1, 'b': 2, 'c': 3}
assert word_ranks('a A b B c', 2) == {'a': 1, 'b': 2}
assert word_ranks('', 5) == {}
assert word_ranks('x y z', 0) == {}
assert word_ranks('x y z', -3) == {}
