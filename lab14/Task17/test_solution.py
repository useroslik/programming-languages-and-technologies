import unittest
from solution import cart_total


class CartTests(unittest.TestCase):
    def test_one_product(self):
        self.assertEqual(cart_total([(100, 2)]), 200)

    def test_several_products(self):
        self.assertEqual(cart_total([(100, 2), (50, 3)]), 350)

    def test_zero_price(self):
        self.assertEqual(cart_total([(0, 5)]), 0)

    def test_fractional_price(self):
        self.assertAlmostEqual(cart_total([(12.5, 4)]), 50)

    def test_empty_cart(self):
        self.assertEqual(cart_total([]), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            cart_total([(-10, 1)])

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            cart_total([(10, 0)])

    def test_fractional_quantity(self):
        with self.assertRaises(ValueError):
            cart_total([(10, 1.5)])

    def test_invalid_item_structure(self):
        with self.assertRaises(ValueError):
            cart_total([(10,)])


if __name__ == "__main__":
    unittest.main()
