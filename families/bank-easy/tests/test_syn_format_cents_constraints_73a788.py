import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert format_cents(None) == "$0.00"
assert format_cents("") == "$0.00"
assert format_cents([]) == "$0.00"
assert format_cents([123, 123]) == "$2.46"
assert format_cents(-123) == "-$1.23"
assert format_cents(123456789012345) == "$1,234,567,890,123.45"
