import unittest
import threats


class TestLab(unittest.TestCase):
    def test_rank(self):
        self.assertEqual(threats.rank(threats.RISKS)[0][:2], (20, 10))
