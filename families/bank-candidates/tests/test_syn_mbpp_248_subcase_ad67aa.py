import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert abs(harmonic_number(0) - 0.0) < 1e-12
assert abs(harmonic_number(1) - 1.0) < 1e-12
assert abs(harmonic_number(2) - 1.5) < 1e-12
assert abs(harmonic_number(3) - 1.8333333333333333) < 1e-12
assert abs(harmonic_number(5) - 2.283333333333333) < 1e-12
assert abs(harmonic_number(10) - 2.9289682539682538) < 1e-12
