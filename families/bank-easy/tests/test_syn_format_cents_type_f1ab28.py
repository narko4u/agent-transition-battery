import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert format_cents_info(0) == ('$0.00', 1, 1)
assert format_cents_info(5) == ('$0.05', 1, 1)
assert format_cents_info(123) == ('$1.23', 1, 1)
assert format_cents_info(123456) == ('$1,234.56', 2, 1)
assert format_cents_info(1234567) == ('$12,345.67', 2, 2)
assert format_cents_info(-123456789) == ('-$1,234,567.89', 3, 1)
