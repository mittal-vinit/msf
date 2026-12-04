import unittest

from shipping.rates import shipping_cost


class RatesTest(unittest.TestCase):
    def test_light(self):
        self.assertEqual(shipping_cost(0.5), 4.50)

    def test_medium(self):
        self.assertEqual(shipping_cost(3), 7.00)

    def test_heavy(self):
        self.assertEqual(shipping_cost(10), 12.00)

    def test_rejects_zero(self):
        with self.assertRaises(ValueError):
            shipping_cost(0)


if __name__ == "__main__":
    unittest.main()
