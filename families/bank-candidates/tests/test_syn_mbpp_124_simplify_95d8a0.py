import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert abs(angle_complex(1+0j) - 0.0) < 1e-9
assert abs(angle_complex(1+1j) - 0.7853981633974483) < 1e-9
assert abs(angle_complex(1-1j) - (-0.7853981633974483)) < 1e-9
assert abs(angle_complex(3+4j) - 0.9272952180016122) < 1e-9
assert abs(angle_complex(5-12j) - (-1.176005207095135)) < 1e-9
assert abs(angle_complex(4+3j) - 0.6435011087932844) < 1e-9
