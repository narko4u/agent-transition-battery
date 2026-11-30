import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert convert_flat([]) == []
assert convert_flat(["1", "2.5", "x", 3]) == [1.0, 2.5, "x", 3.0]
assert convert_flat([" 4 ", "-0.5", "abc"]) == [4.0, -0.5, "abc"]
assert convert_flat([True, False, "True"]) == [1.0, 0.0, "True"]
assert convert_flat([None, "1e3", "1,000", 2]) == [None, 1000.0, "1,000", 2.0]
assert convert_flat(["1.2.3", "--2", " 7 "]) == ["1.2.3", "--2", 7.0]
