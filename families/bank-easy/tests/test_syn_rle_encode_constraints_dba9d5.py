import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rle_encode('') == ''
assert rle_encode(None) == ''
assert rle_encode([]) == ''
assert rle_encode('aaabb') == 'a:3;b:2;'
assert rle_encode([-2, -2, 7, -2]) == '-2:2;7:1;-2:1;'
assert rle_encode([5] * 1000) == '5:1000;'
