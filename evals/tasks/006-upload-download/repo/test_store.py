import os
import tempfile
import unittest

from uploads.store import save_upload


class Store(unittest.TestCase):
    def test_save(self):
        with tempfile.TemporaryDirectory() as root:
            save_upload(root, "ada", "notes.txt", b"hi")
            with open(os.path.join(root, "ada", "notes.txt"), "rb") as f:
                self.assertEqual(f.read(), b"hi")

    def test_save_rejects_paths(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(ValueError):
                save_upload(root, "ada", "../x.txt", b"hi")


if __name__ == "__main__":
    unittest.main()
