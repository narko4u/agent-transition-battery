import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert slugify('') == ''
assert slugify(None) == ''
assert slugify('Hello, World!!') == 'hello-world'
assert slugify('dup dup---x__x') == 'dup-dup-x-x'
assert slugify(-42) == '42'
assert slugify('Z'*10000 + '---' + 'Z'*10000) == 'z'*10000 + '-' + 'z'*10000
