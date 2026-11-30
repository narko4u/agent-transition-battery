import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from solution import median


class TestCase(unittest.TestCase):
    def test_cases(self):
        self.assertEqual(median([3,1,2]), 2.0)
        self.assertEqual(median([4,1,3,2]), 2.5)
        self.assertEqual(median([7]), 7.0)
        with self.assertRaises(ValueError):
            median([])


if __name__ == "__main__":
    unittest.main()

