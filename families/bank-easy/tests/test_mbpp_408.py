import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import *  # noqa: F401,F403

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from solution import *  # noqa: F401,F403
from solution import k_smallest_pairs  # noqa: F401



class TestCase(unittest.TestCase):
    def test_cases(self):
        assert k_smallest_pairs([1,3,7],[2,4,6],2)==[[1, 2], [1, 4]]
        assert k_smallest_pairs([1,3,7],[2,4,6],1)==[[1, 2]]
        assert k_smallest_pairs([1,3,7],[2,4,6],7)==[[1, 2], [1, 4], [3, 2], [1, 6], [3, 4], [3, 6], [7, 2]]


if __name__ == "__main__":
    unittest.main()

