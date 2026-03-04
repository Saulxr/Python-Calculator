import unittest
from calculator import sum, sub, mul, div

class TestCalculator(unittest.TestCase):

    def test_sum(self):
        # Test addition
        self.assertEqual(sum(10, 5), 15)
        self.assertEqual(sum(-1, 1), 0)
        self.assertEqual(sum(-1, -1), -2)

    def test_sub(self):
        # Test subtraction
        self.assertEqual(sub(10, 5), 5)
        self.assertEqual(sub(-1, 1), -2)
        self.assertEqual(sub(-1, -1), 0)

    def test_mul(self):
        # Test multiplication
        self.assertEqual(mul(10, 5), 50)
        self.assertEqual(mul(-1, 1), -1)
        self.assertEqual(mul(-1, -1), 1)

    def test_div(self):
        # Test division
        self.assertEqual(div(10, 5), 2)
        self.assertEqual(div(-1, 1), -1)
        self.assertEqual(div(5, 2), 2.5)

if __name__ == '__main__':
    unittest.main()
