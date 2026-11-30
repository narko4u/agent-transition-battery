import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert nth_p_word(["apple", "pear", "plum", "fig"], 1) == "pear"
assert nth_p_word(["apple", "pear", "plum", "fig"], 2) == "plum"
assert nth_p_word(["apple", "pear", "plum", "fig"], 3) is None
assert nth_p_word(["Piano", "apple", "PENCIL", "paper"], 2) == "PENCIL"
assert nth_p_word([], 1) is None
assert nth_p_word(["pear", 42, "", "Plum"], 2) == "Plum"
