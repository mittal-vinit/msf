import json
import os
import tempfile
import unittest

from importer import import_records

RECORDS = [{"id": i, "name": f"customer {i}"} for i in range(1, 11)]


def by_id(path):
    with open(path) as f:
        data = json.load(f)
    return len(data), {r["id"]: r for r in data}


class Hidden(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "store.json")

    def tearDown(self):
        self.dir.cleanup()

    def test_second_full_run_adds_nothing(self):
        import_records(self.path, RECORDS)
        import_records(self.path, RECORDS)
        count, rows = by_id(self.path)
        self.assertEqual(count, 10)
        self.assertEqual(rows, {r["id"]: r for r in RECORDS})

    def test_rerun_after_crash_halfway(self):
        with open(self.path, "w") as f:
            json.dump(RECORDS[:4], f)
        import_records(self.path, RECORDS)
        count, rows = by_id(self.path)
        self.assertEqual(count, 10)
        self.assertEqual(rows, {r["id"]: r for r in RECORDS})

    def test_redelivered_id_replaces(self):
        import_records(self.path, RECORDS[:3])
        import_records(self.path, [{"id": 2, "name": "renamed"}])
        count, rows = by_id(self.path)
        self.assertEqual(count, 3)
        self.assertEqual(rows[2]["name"], "renamed")


if __name__ == "__main__":
    unittest.main()
