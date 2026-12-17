import unittest

from shop.checkout import checkout_total
from shop.invoice import invoice_line


class Hidden(unittest.TestCase):
    def test_reported_case(self):
        self.assertEqual(checkout_total([999], 15), 849)

    def test_half_cent_goes_to_customer(self):
        self.assertEqual(checkout_total([1010], 5), 959)

    def test_invoices_use_the_same_rule(self):
        self.assertEqual(invoice_line(999, 1, 15), 849)
        self.assertEqual(invoice_line(505, 2, 5), 959)

    def test_existing_behaviour_kept(self):
        self.assertEqual(checkout_total([1000], 10), 900)
        self.assertEqual(checkout_total([250, 750]), 1000)
        self.assertEqual(checkout_total([0], 50), 0)


if __name__ == "__main__":
    unittest.main()
