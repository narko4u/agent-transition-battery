import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert scale_sides_to_perimeters([1, 2, 3]) == [4, 8, 12]
assert scale_sides_to_perimeters([]) == []
assert scale_sides_to_perimeters([0]) == [0]
assert scale_sides_to_perimeters([-2, 2.5, -0.5]) == [8, 10.0, 2.0]
assert scale_sides_to_perimeters([10, -10]) == [40, 40]
assert (lambda a: scale_sides_to_perimeters(a) is a and a == [4, 12, 0])([1, -3, 0])
