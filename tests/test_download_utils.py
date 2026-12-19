import unittest
from unittest.mock import patch

from src.download_utils import download_gifts


class TestDownloadGifts(unittest.TestCase):
    @patch("src.download_utils.get_store_elements")
    @patch("src.download_utils.to_store_data")
    def test_downloads_and_extracts_store_elements(self, to_store_data_mock, get_elements_mock):
        store_data = {"elements": [{"title": "A"}]}
        gifts = [{"title": "A"}]
        to_store_data_mock.return_value = store_data
        get_elements_mock.return_value = gifts

        self.assertIs(download_gifts(verbose=False), gifts)
        to_store_data_mock.assert_called_once_with(verbose=False)
        get_elements_mock.assert_called_once_with(store_data)


if __name__ == "__main__":
    unittest.main()
