import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert harmonic_sum(1) == 1.0
assert harmonic_sum(2) == 1.5
assert abs(harmonic_sum(3) - 1.8333333333333333) < 1e-12
assert abs(harmonic_sum(4) - 2.083333333333333) < 1e-12
assert abs(harmonic_sum(5) - 2.283333333333333) < 1e-12
assert abs(harmonic_sum(10) - 2.9289682539682538) < 1e-12
