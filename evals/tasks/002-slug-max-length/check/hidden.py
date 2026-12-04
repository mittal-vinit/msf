import unittest

from textkit.slug import slugify


class Hidden(unittest.TestCase):
    def test_default_unchanged(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")
        self.assertEqual(slugify("A Very Long Title About Many Things"), "a-very-long-title-about-many-things")

    def test_cuts_at_word_boundary(self):
        s = slugify("A Very Long Title About Many Things", max_length=20)
        self.assertLessEqual(len(s), 20)
        self.assertEqual(s, "a-very-long-title")

    def test_never_half_a_word_or_trailing_dash(self):
        title = "Understanding distributed consensus algorithms"
        for n in range(13, 47):
            s = slugify(title, max_length=n)
            self.assertLessEqual(len(s), n)
            self.assertFalse(s.endswith("-"), s)
            full = slugify(title).split("-")
            self.assertEqual(s.split("-"), full[: len(s.split("-"))], (n, s))

    def test_fits_already(self):
        self.assertEqual(slugify("Short one", max_length=50), "short-one")

    def test_empty(self):
        self.assertEqual(slugify("!!!", max_length=10), "")


if __name__ == "__main__":
    unittest.main()
