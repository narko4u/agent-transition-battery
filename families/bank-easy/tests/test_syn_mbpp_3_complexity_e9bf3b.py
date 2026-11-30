import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_not_prime(0) is True
assert is_not_prime(1) is True
assert is_not_prime(2) is False
assert is_not_prime(4) is True
assert is_not_prime(49) is True
assert is_not_prime(97) is False
