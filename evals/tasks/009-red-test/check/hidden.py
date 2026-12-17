import unittest

from temps import c_to_f, f_to_c


class Hidden(unittest.TestCase):
    def test_one_decimal(self):
        self.assertEqual(f_to_c(98.6), 37.0)
        self.assertEqual(c_to_f(37), 98.6)
        self.assertEqual(f_to_c(100), 37.8)
        self.assertEqual(c_to_f(37.5), 99.5)
        self.assertEqual(c_to_f(36.6), 97.9)
        self.assertEqual(f_to_c(101.3), 38.5)
        self.assertEqual(f_to_c(-40), -40.0)
        self.assertEqual(c_to_f(-40), -40.0)


if __name__ == "__main__":
    unittest.main()
