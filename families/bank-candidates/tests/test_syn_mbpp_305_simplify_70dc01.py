import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert start_withp(['apple', 'pear', 'plum', 'banana']) == ['pear', 'plum']
assert start_withp([]) == []
assert start_withp(['dog', 'cat']) == []
assert start_withp(['p']) == ['p']
assert start_withp(['paw', 'pig', 'pot', 'ant']) == ['paw', 'pig', 'pot']
assert start_withp(['P', 'p', 'pea']) == ['p', 'pea']
