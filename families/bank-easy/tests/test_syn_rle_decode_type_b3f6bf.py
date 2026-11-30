import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rle_decode_runs('') == []
assert rle_decode_runs('a3b2') == [('a', 0, 3), ('b', 3, 2)]
assert rle_decode_runs('Q1') == [('Q', 0, 1)]
assert rle_decode_runs('a2a3') == [('a', 0, 2), ('a', 2, 3)]
assert rle_decode_runs('x12y1') == [('x', 0, 12), ('y', 12, 1)]
assert rle_decode_runs('m1n2o10') == [('m', 0, 1), ('n', 1, 2), ('o', 3, 10)]
