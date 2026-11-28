import unittest

from src.message_utils import to_message
from src.webhook_utils import DISCORD_GIFT_HEADER, WEBHOOK_KEYWORD_GIFT


def make_gift():
    return {
        "title": "Some Game",
        "urlSlug": "some-game",
        "keyImages": [{"type": "OfferImageWide", "url": "https://example.com/wide.png"}],
        "customAttributes": [{"key": "genre", "value": "RPG"}],
    }


class TestToMessage(unittest.TestCase):
    def test_message_contains_header_meta_attributes_and_images(self):
        message = to_message(make_gift(), webhook_keyword=WEBHOOK_KEYWORD_GIFT)
        self.assertTrue(message.startswith(DISCORD_GIFT_HEADER))
        self.assertIn("`title:` Some Game", message)
        self.assertIn("`urlSlug:` some-game", message)
        self.assertIn("`genre:` RPG", message)
        self.assertIn("https://example.com/wide.png", message)


if __name__ == "__main__":
    unittest.main()
