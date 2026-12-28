import unittest
from pricing import checkout_total


class PricingTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(checkout_total(100, 3), 300)

    def test_quantity(self):
        with self.assertRaises(ValueError):
            checkout_total(100, 0)
