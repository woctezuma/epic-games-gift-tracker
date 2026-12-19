import unittest
from unittest.mock import patch

from src.gift_utils import (
    is_a_new_gift,
    post_new_gift_wrapping_images_to_discord,
    post_new_gifts_to_discord,
)
from src.webhook_utils import WEBHOOK_KEYWORD_GIFT, WEBHOOK_KEYWORD_WRAPPING


def make_gift(title, product_slug="product-slug", wrapping_url="https://example.com/wrapping.png"):
    return {
        "title": title,
        "urlSlug": f"{title}-slug",
        "productSlug": product_slug,
        "keyImages": [{"type": "VaultClosed", "url": wrapping_url}],
        "customAttributes": [],
    }


class TestIsANewGift(unittest.TestCase):
    def test_detects_new_and_existing_gifts(self):
        previous_gifts = [make_gift("Existing")]

        self.assertTrue(is_a_new_gift(make_gift("New"), previous_gifts))
        self.assertFalse(is_a_new_gift(make_gift("Existing"), previous_gifts))


class TestPostNewGiftsToDiscord(unittest.TestCase):
    @patch("src.gift_utils.post_message_to_discord_using_keyword")
    def test_posts_only_new_gifts(self, post_mock):
        gifts = [make_gift("Existing"), make_gift("New")]
        previous_gifts = [make_gift("Existing")]

        post_new_gifts_to_discord(gifts, previous_gifts)

        post_mock.assert_called_once()
        message = post_mock.call_args.args[0]
        self.assertIn("New", message)
        self.assertNotIn("Existing", message)
        self.assertEqual(post_mock.call_args.kwargs, {"webhook_keyword": WEBHOOK_KEYWORD_GIFT})


class TestPostNewGiftWrappingImagesToDiscord(unittest.TestCase):
    @patch("src.gift_utils.post_message_to_discord_using_keyword")
    def test_posts_only_new_non_empty_wrapping_images(self, post_mock):
        gifts = [
            make_gift("New", product_slug=None, wrapping_url="https://example.com/new.png"),
            make_gift("Duplicate", product_slug=None, wrapping_url="https://example.com/new.png"),
            make_gift("Existing", product_slug=None, wrapping_url="https://example.com/old.png"),
            make_gift("Missing", product_slug=None, wrapping_url=None),
            make_gift("Unwrapped", wrapping_url="https://example.com/ignored.png"),
        ]
        previous_gifts = [make_gift("Previous", wrapping_url="https://example.com/old.png")]

        post_new_gift_wrapping_images_to_discord(gifts, previous_gifts)

        post_mock.assert_called_once_with(
            "https://example.com/new.png",
            webhook_keyword=WEBHOOK_KEYWORD_WRAPPING,
        )


if __name__ == "__main__":
    unittest.main()
