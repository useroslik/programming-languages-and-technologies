import unittest
from solution import celsius_to_fahrenheit


class TemperatureTests(unittest.TestCase):
    def test_freezing_point(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(0), 32)

    def test_boiling_point(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(100), 212)

    def test_negative_forty(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(-40), -40)

    def test_fractional_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(36.6), 97.88)

    def test_negative_temperature(self):
        self.assertAlmostEqual(celsius_to_fahrenheit(-10), 14)

    def test_invalid_string(self):
        with self.assertRaises(ValueError):
            celsius_to_fahrenheit("20")

    def test_invalid_boolean(self):
        with self.assertRaises(ValueError):
            celsius_to_fahrenheit(True)


if __name__ == "__main__":
    unittest.main()
