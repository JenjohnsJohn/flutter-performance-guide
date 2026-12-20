from frames import summary
import unittest
class Budget(unittest.TestCase):
    def test_frequency(self):
        self.assertEqual(summary([10,11,16],60)['over_budget'],0)
        self.assertEqual(summary([10,11,16],120)['over_budget'],3)
        self.assertEqual(summary(list(range(1,21)),60)['p95_ms'],19)
        self.assertRaises(ValueError,summary,[float('nan')],60)
