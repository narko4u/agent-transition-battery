import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert word_freq("", 5) == []
assert word_freq(None, 5) == [] and word_freq("Hello", None) == []
assert word_freq("b a b a c c", 3) == [('a', 2), ('b', 2), ('c', 2)]
assert word_freq("a b", -1) == [] and word_freq("a b", 0) == []
assert word_freq("Hello, hello! WORLD world 123", 5) == [('hello', 2), ('world', 2)]
assert word_freq("ab " * 10000 + "c", 2) == [('ab', 10000), ('c', 1)]
