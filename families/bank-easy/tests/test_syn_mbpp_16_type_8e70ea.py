import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert text_lowercase_underscore_indices("abc_def") == [0]
assert text_lowercase_underscore_indices("abc def_ghi x_y") == [4, 12]
assert text_lowercase_underscore_indices("abc_def_ghi_jkl") == [0]
assert text_lowercase_underscore_indices("abc DEF_ghi Abc_def") == [13]
assert text_lowercase_underscore_indices("a_b_c d_e_f") == [0, 6]
assert text_lowercase_underscore_indices("abc__def a__b _a_ a_b_") == [18]
