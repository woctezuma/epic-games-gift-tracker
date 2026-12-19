import unittest

from src.webhook_utils import (
    DISCORD_FREE_HEADER,
    DISCORD_GIFT_HEADER,
    DISCORD_NEW_HEADER,
    DISCORD_TROPHY_HEADER,
    DISCORD_WRAPPING_HEADER,
    WEBHOOK_KEYWORD_FREE,
    WEBHOOK_KEYWORD_GIFT,
    WEBHOOK_KEYWORD_NEW,
    WEBHOOK_KEYWORD_TROPHY,
    WEBHOOK_KEYWORD_WRAPPING,
    to_discord_header,
)


class TestToDiscordHeader(unittest.TestCase):
    def test_maps_keywords_to_headers(self):
        headers = {
            WEBHOOK_KEYWORD_NEW: DISCORD_NEW_HEADER,
            WEBHOOK_KEYWORD_FREE: DISCORD_FREE_HEADER,
            WEBHOOK_KEYWORD_TROPHY: DISCORD_TROPHY_HEADER,
            WEBHOOK_KEYWORD_GIFT: DISCORD_GIFT_HEADER,
            WEBHOOK_KEYWORD_WRAPPING: DISCORD_WRAPPING_HEADER,
        }

        for keyword, header in headers.items():
            with self.subTest(keyword=keyword):
                self.assertEqual(to_discord_header(keyword), header)

    def test_unknown_keywords_have_no_header(self):
        self.assertEqual(to_discord_header("unknown"), "")
        self.assertEqual(to_discord_header(None), "")


if __name__ == "__main__":
    unittest.main()
