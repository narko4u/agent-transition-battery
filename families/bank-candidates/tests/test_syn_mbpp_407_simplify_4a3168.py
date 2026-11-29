import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rearrange_bigger(12) == 21
assert rearrange_bigger(21) == -1
assert rearrange_bigger(123) == 132
assert rearrange_bigger(132) == 213
assert rearrange_bigger(120) == 201
assert rearrange_bigger(987654) == -1
