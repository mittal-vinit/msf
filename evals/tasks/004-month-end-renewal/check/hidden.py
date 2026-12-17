import unittest
from datetime import date

from subs.renewal import next_renewal


class Hidden(unittest.TestCase):
    def test_reported_case(self):
        self.assertEqual(next_renewal(date(2027, 1, 31)), date(2027, 2, 28))

    def test_leap_year(self):
        self.assertEqual(next_renewal(date(2028, 1, 31)), date(2028, 2, 29))
        self.assertEqual(next_renewal(date(2028, 1, 30)), date(2028, 2, 29))

    def test_other_month_ends(self):
        self.assertEqual(next_renewal(date(2027, 3, 31)), date(2027, 4, 30))
        self.assertEqual(next_renewal(date(2027, 8, 31)), date(2027, 9, 30))
        self.assertEqual(next_renewal(date(2027, 12, 31)), date(2028, 1, 31))

    def test_ordinary_dates(self):
        self.assertEqual(next_renewal(date(2027, 4, 1)), date(2027, 5, 1))
        self.assertEqual(next_renewal(date(2027, 2, 15)), date(2027, 3, 15))
        self.assertEqual(next_renewal(date(2027, 12, 5)), date(2028, 1, 5))


if __name__ == "__main__":
    unittest.main()
