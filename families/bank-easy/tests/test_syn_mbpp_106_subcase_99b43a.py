import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert append_list_to_tuple((1, 2), [3, 4]) == (1, 2, 3, 4)
assert append_list_to_tuple((), [1]) == (1,)
assert append_list_to_tuple((1,), []) == (1,)
assert append_list_to_tuple(("a", "b"), ["c"]) == ("a", "b", "c")
assert append_list_to_tuple((1, 2), [2, 1]) == (1, 2, 2, 1)
assert append_list_to_tuple((None,), [False]) == (None, False)
