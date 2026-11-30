import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

assert (lambda r: r is not None and 3*r[0] + 5*r[1] == 1)(find_coprime_solution(3, 5, 1))
assert (lambda r: r is not None and 3*r[0] + 5*r[1] == -7)(find_coprime_solution(3, 5, -7))
assert (lambda r: r is not None and 8*r[0] + 13*r[1] == 0)(find_coprime_solution(8, 13, 0))
assert (lambda r: r is not None and 1*r[0] + 1*r[1] == 5)(find_coprime_solution(1, 1, 5))
assert (lambda r: r is not None and 2*r[0] + 5*r[1] == 3)(find_coprime_solution(2, 5, 3))
assert find_coprime_solution(6, 9, 3) is None
