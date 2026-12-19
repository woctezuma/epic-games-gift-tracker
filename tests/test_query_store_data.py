import unittest
from unittest.mock import patch

from src.query_store_data import to_store_data


class TestToStoreData(unittest.TestCase):
    @patch("src.query_store_data.send_get_request_to_api")
    def test_extracts_search_store_data(self, send_mock):
        store_data = {"elements": [{"title": "A"}]}
        send_mock.return_value = {"data": {"Catalog": {"searchStore": store_data}}}

        self.assertIs(to_store_data(verbose=False), store_data)
        send_mock.assert_called_once_with(verbose=False)

    def test_invalid_payloads_return_none(self):
        for data in (None, {}, {"data": None}):
            with self.subTest(data=data), patch(
                "src.query_store_data.send_get_request_to_api", return_value=data
            ) as send_mock:
                self.assertIsNone(to_store_data())
                send_mock.assert_called_once_with(verbose=True)


if __name__ == "__main__":
    unittest.main()
