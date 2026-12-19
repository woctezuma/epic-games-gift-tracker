import unittest
from unittest.mock import Mock, patch

from src.api import EPIC_GAMES_API_URL, send_get_request_to_api, to_data


class TestToData(unittest.TestCase):
    def test_success_returns_json(self):
        payload = {"data": {"Catalog": {}}}
        response = Mock(ok=True)
        response.json.return_value = payload

        self.assertEqual(to_data(response), payload)
        response.json.assert_called_once_with()

    def test_failure_returns_none_and_prints_status(self):
        response = Mock(ok=False, status_code=503)

        with patch("builtins.print") as print_mock:
            self.assertIsNone(to_data(response))

        print_mock.assert_called_once_with("Status code = 503")
        response.json.assert_not_called()

    def test_failure_can_be_silent(self):
        response = Mock(ok=False, status_code=500)

        with patch("builtins.print") as print_mock:
            self.assertIsNone(to_data(response, verbose=False))

        print_mock.assert_not_called()


class TestSendGetRequestToApi(unittest.TestCase):
    @patch("src.api.to_data")
    @patch("src.api.requests.get")
    def test_gets_api_url_and_forwards_verbose(self, get_mock, to_data_mock):
        payload = {"data": {}}
        response = Mock()
        get_mock.return_value = response
        to_data_mock.return_value = payload

        self.assertEqual(send_get_request_to_api(verbose=False), payload)

        get_mock.assert_called_once_with(url=EPIC_GAMES_API_URL)
        to_data_mock.assert_called_once_with(response, verbose=False)


if __name__ == "__main__":
    unittest.main()
