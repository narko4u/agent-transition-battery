import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert rotate_indices([10,20,30,40],1)==[3,0,1,2]
assert rotate_indices([1,2,3],-1)==[1,2,0]
assert rotate_indices([1,2,3],5)==[1,2,0]
assert rotate_indices([],3)==[]
assert rotate_indices([7],100)==[0]
assert rotate_indices(['a','b','c','d','e'],-2)==[2,3,4,0,1]
