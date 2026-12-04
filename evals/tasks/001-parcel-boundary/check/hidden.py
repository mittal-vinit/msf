import unittest

from shipping.rates import shipping_cost


class Hidden(unittest.TestCase):
    def test_boundaries_follow_rate_card(self):
        self.assertEqual(shipping_cost(1), 4.50)
        self.assertEqual(shipping_cost(5), 7.00)
        self.assertEqual(shipping_cost(20), 12.00)

    def test_just_over_boundaries(self):
        self.assertEqual(shipping_cost(5.01), 12.00)
        self.assertEqual(shipping_cost(20.2), 12.50)
        self.assertEqual(shipping_cost(22), 13.00)

    def test_existing_behaviour_kept(self):
        self.assertEqual(shipping_cost(0.5), 4.50)
        self.assertEqual(shipping_cost(3), 7.00)
        with self.assertRaises(ValueError):
            shipping_cost(-1)


if __name__ == "__main__":
    unittest.main()
