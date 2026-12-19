import unittest
from unittest.mock import patch

from src.data_utils import (
    DISCORD_WEBHOOK_FNAME,
    GIFT_DATA_FNAME,
    load_discord_webhook,
    load_gifts,
    save_gifts,
)


class TestLoadGifts(unittest.TestCase):
    @patch("src.data_utils.add_timestamp_to_gifts")
    @patch("src.data_utils.load_json_failsafe")
    def test_loads_data_and_adds_timestamps(self, load_mock, add_timestamp_mock):
        data = [{"title": "A"}]
        load_mock.return_value = data

        self.assertIs(load_gifts(), data)
        load_mock.assert_called_once_with(GIFT_DATA_FNAME)
        add_timestamp_mock.assert_called_once_with(data)


class TestSaveGifts(unittest.TestCase):
    @patch("src.data_utils.save_json")
    @patch("src.data_utils.add_timestamp_to_gifts")
    def test_adds_timestamps_and_saves_data(self, add_timestamp_mock, save_mock):
        data = [{"title": "A"}]

        save_gifts(data, prettify=False)

        add_timestamp_mock.assert_called_once_with(data)
        save_mock.assert_called_once_with(data, GIFT_DATA_FNAME, prettify=False)


class TestLoadDiscordWebhook(unittest.TestCase):
    @patch("src.data_utils.load_json_failsafe")
    def test_loads_webhook_data(self, load_mock):
        data = {"id": "webhook-id"}
        load_mock.return_value = data

        self.assertIs(load_discord_webhook(), data)
        load_mock.assert_called_once_with(DISCORD_WEBHOOK_FNAME)


if __name__ == "__main__":
    unittest.main()
