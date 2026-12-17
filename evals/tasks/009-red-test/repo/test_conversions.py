import unittest

from temps import c_to_f, f_to_c


class Conversions(unittest.TestCase):
    def test_boiling(self):
        self.assertEqual(f_to_c(212), 100.0)

    def test_body_temperature(self):
        self.assertEqual(f_to_c(100), 37.8)
        self.assertEqual(c_to_f(36.6), 97.9)


if __name__ == "__main__":
    unittest.main()
