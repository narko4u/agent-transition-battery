import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert set_even_bits_up_to_msb(0) == 0
assert set_even_bits_up_to_msb(1) == 1
assert set_even_bits_up_to_msb(2) == 3
assert set_even_bits_up_to_msb(6) == 7
assert set_even_bits_up_to_msb(8) == 13
assert set_even_bits_up_to_msb(16) == 21
