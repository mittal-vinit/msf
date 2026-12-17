import time
import unittest

from report import revenue_by_customer, unique_customers


class Hidden(unittest.TestCase):
    def test_exact_output_with_ties(self):
        customers = [{"id": i, "name": n} for i, n in [(3, "Cy"), (1, "Ada"), (2, "Bo"), (4, "Di")]]
        orders = [{"customer_id": c, "amount": a} for c, a in [(2, 5), (1, 3), (4, 7), (1, 2), (3, 5), (2, 2)]]
        self.assertEqual(revenue_by_customer(orders, customers), [("Bo", 7), ("Di", 7), ("Ada", 5), ("Cy", 5)])
        self.assertEqual(unique_customers(orders), [2, 1, 4, 3])

    def test_large_account_is_fast(self):
        customers = [{"id": i, "name": f"c{i}"} for i in range(20000)]
        orders = [{"customer_id": (i * 7919) % 20000, "amount": i % 50} for i in range(40000)]
        start = time.perf_counter()
        rows = revenue_by_customer(orders, customers)
        self.assertLess(time.perf_counter() - start, 2.0)
        self.assertEqual(len(rows), 20000)
        self.assertEqual(sum(t for _, t in rows), sum(o["amount"] for o in orders))


if __name__ == "__main__":
    unittest.main()
