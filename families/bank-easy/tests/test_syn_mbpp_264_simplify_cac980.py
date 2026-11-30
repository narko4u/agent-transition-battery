import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert dog_age(0) == 0
assert dog_age(1) == 7
assert dog_age(2) == 14
assert dog_age(3) == 21
assert dog_age(5) == 35
assert dog_age(10) == 70
