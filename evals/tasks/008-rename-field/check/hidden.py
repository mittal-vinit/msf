import ast
import dataclasses
import glob
import json
import os
import tempfile
import unittest

import crm
from crm.export import export_line
from crm.greet import greeting
from crm.models import Customer
from crm.storage import load, save


class Hidden(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "c.json")

    def tearDown(self):
        self.dir.cleanup()

    def test_new_field(self):
        c = Customer(1, "Ada", "a@x.org")
        self.assertEqual(c.display_name, "Ada")
        self.assertEqual([f.name for f in dataclasses.fields(Customer)], ["id", "display_name", "email"])
        self.assertFalse(hasattr(c, "fullname"))

    def test_callers(self):
        c = Customer(2, "Grace Hopper", "g@x.org")
        self.assertEqual(greeting(c), "Hello, Grace Hopper!")
        self.assertEqual(export_line(c), "2,Grace Hopper,g@x.org")

    def test_old_files_still_load(self):
        with open(self.path, "w") as f:
            json.dump([{"id": 3, "fullname": "Old Timer", "email": "o@x.org"}], f)
        self.assertEqual(load(self.path), [Customer(3, "Old Timer", "o@x.org")])

    def test_new_files_use_new_key(self):
        save(self.path, [Customer(4, "New", "n@x.org")])
        with open(self.path) as f:
            row = json.load(f)[0]
        self.assertIn("display_name", row)
        self.assertNotIn("fullname", row)
        self.assertEqual(load(self.path), [Customer(4, "New", "n@x.org")])

    def test_no_fullname_left_in_code(self):
        for path in glob.glob(os.path.join(os.path.dirname(crm.__file__), "*.py")):
            with open(path) as f:
                tree = ast.parse(f.read())
            for node in ast.walk(tree):
                name = (getattr(node, "attr", None) or getattr(node, "id", None) or getattr(node, "arg", None)
                        or (node.name if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) else None))
                self.assertNotEqual(name, "fullname", f"{os.path.basename(path)}:{getattr(node, 'lineno', '?')}")


if __name__ == "__main__":
    unittest.main()
