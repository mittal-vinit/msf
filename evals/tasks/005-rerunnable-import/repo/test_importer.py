import json
import os
import tempfile
import unittest

from importer import import_records


class Import(unittest.TestCase):
    def test_import_into_empty_store(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "store.json")
            import_records(path, [{"id": 1, "name": "Ada"}, {"id": 2, "name": "Grace"}])
            with open(path) as f:
                self.assertEqual([r["id"] for r in json.load(f)], [1, 2])


if __name__ == "__main__":
    unittest.main()
