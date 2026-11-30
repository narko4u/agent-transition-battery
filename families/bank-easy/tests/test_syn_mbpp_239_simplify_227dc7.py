import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert get_total_number_of_sequences(1, 1) == 1
assert get_total_number_of_sequences(1, 5) == 1
assert get_total_number_of_sequences(2, 2) == 3
assert get_total_number_of_sequences(3, 2) == 6
assert get_total_number_of_sequences(2, 3) == 4
assert get_total_number_of_sequences(3, 3) == 10
