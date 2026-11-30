import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert find_tuples([], 3) == []
assert find_tuples(None, 3) == []
assert find_tuples([(10,20),(5,5),(10,20),(3,15)], 5) == [(10,20),(5,5),(10,20)]
assert find_tuples([(-3,6),(-1,3),(0,9),(-6,-9)], 3) == [(-3,6),(0,9),(-6,-9)]
assert find_tuples([(2,4),(2,None),(None,6),(4,8)], 2) == [(2,4),(4,8)]
assert find_tuples([(2*i, 4*i) for i in range(1000)], 2) == [(2*i, 4*i) for i in range(1000)]
