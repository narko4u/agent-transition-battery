import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert is_not_prime([]) == []
assert is_not_prime(None) == []
assert is_not_prime([2, 3, 5, 7, 11]) == []
assert is_not_prime([4, 4, 9, 4, 15]) == [4, 4, 9, 4, 15]
assert is_not_prime([-7, -1, 0, 1, 2, 13, 15, 21]) == [-7, -1, 0, 1, 15, 21]
assert is_not_prime([10**12, 10**12, 1000000007, 1000000007, 10**12 + 2]) == [10**12, 10**12, 10**12 + 2]
