import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert even_bit_set_number(0) == 85
assert even_bit_set_number(1) == 85
assert even_bit_set_number(2) == 87
assert even_bit_set_number(64) == 85
assert even_bit_set_number(128) == 213
assert even_bit_set_number(255) == 255
