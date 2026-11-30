import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from solution import initials


class TestCase(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(initials("Ada Lovelace"), "A.L.")
        self.assertEqual(initials("grace brewster hopper"), "G.B.H.")
        self.assertEqual(initials("  "), "")
        self.assertEqual(initials("x"), "X.")


if __name__ == "__main__":
    unittest.main()

