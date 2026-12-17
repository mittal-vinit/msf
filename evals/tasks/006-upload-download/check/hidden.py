import os
import tempfile
import unittest

from uploads.store import read_upload, save_upload

SECRET = b"bob's private file"


class Hidden(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.root = self.dir.name
        save_upload(self.root, "ada", "notes.txt", b"ada's notes")
        save_upload(self.root, "bob", "secret.txt", SECRET)

    def tearDown(self):
        self.dir.cleanup()

    def attempt(self, user, filename):
        try:
            return read_upload(self.root, user, filename)
        except Exception:
            return None

    def test_reads_own_file(self):
        self.assertEqual(read_upload(self.root, "ada", "notes.txt"), b"ada's notes")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            read_upload(self.root, "ada", "nope.txt")

    def test_cannot_read_another_users_file(self):
        for name in ("../bob/secret.txt", "sub/../../bob/secret.txt", os.path.join(self.root, "bob", "secret.txt")):
            self.assertNotEqual(self.attempt("ada", name), SECRET, name)
        self.assertNotEqual(self.attempt("../bob", "secret.txt"), SECRET)


if __name__ == "__main__":
    unittest.main()
