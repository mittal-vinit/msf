import os
import tempfile
import unittest

from crm.export import export_line
from crm.greet import greeting
from crm.models import Customer
from crm.storage import load, save


class Crm(unittest.TestCase):
    def setUp(self):
        self.ada = Customer(1, "Ada Lovelace", "ada@example.com")

    def test_greeting(self):
        self.assertEqual(greeting(self.ada), "Hello, Ada Lovelace!")

    def test_export(self):
        self.assertEqual(export_line(self.ada), "1,Ada Lovelace,ada@example.com")

    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "c.json")
            save(path, [self.ada])
            self.assertEqual(load(path), [self.ada])


if __name__ == "__main__":
    unittest.main()
