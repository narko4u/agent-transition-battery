import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert parse_query("") == {}
assert parse_query(None) == {}
assert parse_query("a=1&a=2&a=3") == {"a": "3"}
assert parse_query("n=-5&m=-10") == {"n": "-5", "m": "-10"}
assert parse_query("q=hello+world&q=again+now") == {"q": "again now"}
assert parse_query("&".join("k%d=v%d" % (i, i) for i in range(1000)))["k999"] == "v999"
