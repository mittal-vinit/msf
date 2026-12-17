import unittest

from shop.checkout import checkout_total
from shop.invoice import invoice_line


class Shop(unittest.TestCase):
    def test_checkout_with_coupon(self):
        self.assertEqual(checkout_total([1000], 10), 900)

    def test_checkout_without_coupon(self):
        self.assertEqual(checkout_total([250, 750]), 1000)

    def test_invoice_line(self):
        self.assertEqual(invoice_line(2000, 2, 10), 3600)


if __name__ == "__main__":
    unittest.main()
