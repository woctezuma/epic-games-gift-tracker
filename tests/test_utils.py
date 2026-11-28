import unittest

from src.utils import unique


class TestUnique(unittest.TestCase):
    def test_removes_duplicates_preserving_order(self):
        self.assertEqual(unique([1, 2, 2, 3, 1]), [1, 2, 3])

    def test_empty_input(self):
        self.assertEqual(unique([]), [])

    def test_no_duplicates(self):
        self.assertEqual(unique(["a", "b"]), ["a", "b"])


if __name__ == "__main__":
    unittest.main()
