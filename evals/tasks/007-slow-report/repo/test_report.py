import unittest

from report import revenue_by_customer


class Report(unittest.TestCase):
    def test_totals_highest_first(self):
        customers = [{"id": 1, "name": "Ada"}, {"id": 2, "name": "Grace"}]
        orders = [{"customer_id": 1, "amount": 5}, {"customer_id": 2, "amount": 9}, {"customer_id": 1, "amount": 1}]
        self.assertEqual(revenue_by_customer(orders, customers), [("Grace", 9), ("Ada", 6)])


if __name__ == "__main__":
    unittest.main()
