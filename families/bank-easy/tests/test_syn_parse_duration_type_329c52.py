import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert parse_duration("") == (0, ())
assert parse_duration("90s") == (90, ("s",))
assert parse_duration("2m") == (120, ("m",))
assert parse_duration("1h45s") == (3645, ("h", "s"))
assert parse_duration("1h30m45s") == (5445, ("h", "m", "s"))
assert parse_duration("0h0m0s") == (0, ("h", "m", "s"))
