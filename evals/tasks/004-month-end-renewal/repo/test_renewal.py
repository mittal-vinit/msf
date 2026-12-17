import unittest
from datetime import date

from subs.renewal import next_renewal


class Renewal(unittest.TestCase):
    def test_start_of_month(self):
        self.assertEqual(next_renewal(date(2027, 4, 1)), date(2027, 5, 1))


if __name__ == "__main__":
    unittest.main()
