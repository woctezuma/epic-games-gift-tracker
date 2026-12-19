import unittest
from unittest.mock import Mock, patch

from src.discord_utils import (
    DISCORD_API_URL,
    get_webhook_id,
    get_webhook_url,
    post_message_to_discord,
    post_message_to_discord_using_keyword,
)


class TestGetWebhookId(unittest.TestCase):
    @patch("src.discord_utils.load_discord_webhook")
    def test_gets_default_custom_and_missing_ids(self, load_mock):
        load_mock.return_value = {"id": "default-id", "gift": "gift-id"}

        self.assertEqual(get_webhook_id(), "default-id")
        self.assertEqual(get_webhook_id("gift"), "gift-id")
        self.assertIsNone(get_webhook_id("missing"))


class TestGetWebhookUrl(unittest.TestCase):
    def test_appends_id_to_discord_api_url(self):
        self.assertEqual(get_webhook_url("webhook-id"), f"{DISCORD_API_URL}webhook-id")


class TestPostMessageToDiscord(unittest.TestCase):
    @patch("src.discord_utils.requests.post")
    def test_posts_message_to_webhook(self, post_mock):
        response = Mock()
        post_mock.return_value = response

        self.assertIs(post_message_to_discord("Hello", "webhook-id"), response)
        post_mock.assert_called_once_with(
            url=f"{DISCORD_API_URL}webhook-id",
            json={"content": "Hello"},
        )

    @patch("src.discord_utils.requests.post")
    def test_skips_missing_webhook_or_empty_message(self, post_mock):
        self.assertIsNone(post_message_to_discord("Hello", None))
        self.assertIsNone(post_message_to_discord("", "webhook-id"))
        post_mock.assert_not_called()


class TestPostMessageToDiscordUsingKeyword(unittest.TestCase):
    @patch("src.discord_utils.post_message_to_discord")
    @patch("src.discord_utils.get_webhook_id")
    def test_resolves_webhook_keyword(self, get_id_mock, post_mock):
        response = Mock()
        get_id_mock.return_value = "webhook-id"
        post_mock.return_value = response

        result = post_message_to_discord_using_keyword("Hello", "gift")

        self.assertIs(result, response)
        get_id_mock.assert_called_once_with("gift")
        post_mock.assert_called_once_with("Hello", "webhook-id")


if __name__ == "__main__":
    unittest.main()
