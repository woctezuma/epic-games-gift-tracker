import unittest

from src.parse_store_data import get_store_elements, get_total_num_store_elements


class TestParseStoreData(unittest.TestCase):
    def setUp(self):
        self.store_data = {
            "paging": {"total": 1},
            "elements": [{"title": "A"}],
        }

    def test_gets_total_num_store_elements(self):
        self.assertEqual(get_total_num_store_elements(self.store_data), 1)

    def test_gets_store_elements(self):
        self.assertIs(get_store_elements(self.store_data), self.store_data["elements"])


if __name__ == "__main__":
    unittest.main()
