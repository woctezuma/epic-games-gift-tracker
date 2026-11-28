import unittest

from src.formatting_utils import (
    concatenate_items,
    concatenate_lines,
    concatenate_values,
)


class TestConcatenateLines(unittest.TestCase):
    def test_multiple_lines(self):
        self.assertEqual(concatenate_lines(["a", "b"]), "\n- a\n- b\n")

    def test_single_line(self):
        self.assertEqual(concatenate_lines(["a"]), "\n- a\n")


class TestConcatenateValues(unittest.TestCase):
    def test_deduplicates_values_preserving_order(self):
        dico = {"k1": "v", "k2": "v", "k3": "w"}
        self.assertEqual(concatenate_values(dico), "\n- v\n- w\n")


class TestConcatenateItems(unittest.TestCase):
    def test_formats_key_value_pairs(self):
        self.assertEqual(concatenate_items({"title": "Game"}), "\n- `title:` Game\n")


if __name__ == "__main__":
    unittest.main()
