import unittest
from solution import calculate


class CalculatorTests(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(calculate(2, 3, "+"), 5)

    def test_subtraction(self):
        self.assertEqual(calculate(10, 4, "-"), 6)

    def test_multiplication(self):
        self.assertEqual(calculate(3, 4, "*"), 12)

    def test_division(self):
        self.assertAlmostEqual(calculate(10, 4, "/"), 2.5)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(5, 0, "/")

    def test_unknown_operation(self):
        with self.assertRaises(ValueError):
            calculate(5, 2, "%")

    def test_negative_operands(self):
        self.assertEqual(calculate(-3, 2, "+"), -1)

    def test_invalid_operand(self):
        with self.assertRaises(ValueError):
            calculate("5", 2, "+")


if __name__ == "__main__":
    unittest.main()
