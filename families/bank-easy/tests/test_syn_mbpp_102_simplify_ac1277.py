import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert snake_to_camel("hello_world") == "helloWorld"
assert snake_to_camel("foo_bar_baz") == "fooBarBaz"
assert snake_to_camel("a_b") == "aB"
assert snake_to_camel("one_two_three_four") == "oneTwoThreeFour"
assert snake_to_camel("snake_case_string") == "snakeCaseString"
assert snake_to_camel("already_camel") == "alreadyCamel"
