import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert human_bytes_parts(999) == ("999", "B")
assert human_bytes_parts(1000) == ("1", "KB")
assert human_bytes_parts(1500) == ("1.5", "KB")
assert human_bytes_parts(12500) == ("12.5", "KB")
assert human_bytes_parts(1500000) == ("1.5", "MB")
assert human_bytes_parts(2500000000) == ("2.5", "GB")
