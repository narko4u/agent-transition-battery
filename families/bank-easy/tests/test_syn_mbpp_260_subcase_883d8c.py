import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_nsw_prime(3) == True
assert is_nsw_prime(7) == True
assert is_nsw_prime(17) == True
assert is_nsw_prime(239) == True
assert is_nsw_prime(99) == False
assert is_nsw_prime(5) == False
