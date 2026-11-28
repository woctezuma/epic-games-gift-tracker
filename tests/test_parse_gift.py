import unittest

from src.parse_gift import (
    MAX_LENGTH,
    get_image_urls_of_all_wrappings,
    get_image_urls_of_intact_wrappings,
    is_dummy_entry,
    is_still_wrapped,
    parse_custom_attributes,
    parse_gift_wrapping_image_url,
    parse_key_images,
    parse_meta_data,
)


def make_gift(**overrides):
    gift = {
        "title": "Some Game",
        "urlSlug": "some-game",
        "productSlug": "some-game-product",
        "keyImages": [
            {"type": "VaultClosed", "url": "https://example.com/wrapping.png"},
            {"type": "OfferImageWide", "url": "https://example.com/wide.png"},
        ],
        "customAttributes": [
            {"key": "genre", "value": "RPG"},
            {"key": "empty", "value": ""},
        ],
    }
    gift.update(overrides)
    return gift


class TestIsDummyEntry(unittest.TestCase):
    def test_dummy_values(self):
        for value in (None, "", "[]"):
            self.assertTrue(is_dummy_entry(value))

    def test_non_dummy_value(self):
        self.assertFalse(is_dummy_entry("content"))


class TestIsStillWrapped(unittest.TestCase):
    def test_wrapped_when_product_slug_missing(self):
        self.assertTrue(is_still_wrapped(make_gift(productSlug=None)))
        self.assertTrue(is_still_wrapped({}))

    def test_unwrapped_when_product_slug_present(self):
        self.assertFalse(is_still_wrapped(make_gift()))


class TestParseMetaData(unittest.TestCase):
    def test_extracts_main_fields(self):
        meta = parse_meta_data(make_gift())
        self.assertEqual(meta, {"title": "Some Game", "urlSlug": "some-game"})

    def test_truncates_long_fields(self):
        meta = parse_meta_data(make_gift(title="x" * (MAX_LENGTH + 50)))
        self.assertEqual(len(meta["title"]), MAX_LENGTH)

    def test_skips_dummy_fields(self):
        meta = parse_meta_data(make_gift(title="", urlSlug="[]"))
        self.assertEqual(meta, {})


class TestParseKeyImages(unittest.TestCase):
    def test_maps_type_to_url(self):
        images = parse_key_images(make_gift())
        self.assertEqual(
            images,
            {"VaultClosed": "https://example.com/wrapping.png", "OfferImageWide": "https://example.com/wide.png"},
        )


class TestParseCustomAttributes(unittest.TestCase):
    def test_skips_dummy_values(self):
        attributes = parse_custom_attributes(make_gift())
        self.assertEqual(attributes, {"genre": "RPG"})


class TestWrappingImageUrls(unittest.TestCase):
    def test_parse_wrapping_image_url(self):
        self.assertEqual(parse_gift_wrapping_image_url(make_gift()), "https://example.com/wrapping.png")

    def test_all_wrappings(self):
        gifts = [make_gift(title="A"), make_gift(title="B", productSlug="b-product")]
        self.assertEqual(
            get_image_urls_of_all_wrappings(gifts),
            ["https://example.com/wrapping.png", "https://example.com/wrapping.png"],
        )

    def test_intact_wrappings_only_include_still_wrapped_gifts(self):
        gifts = [make_gift(title="A", productSlug=None), make_gift(title="B", productSlug="b-product")]
        self.assertEqual(get_image_urls_of_intact_wrappings(gifts), ["https://example.com/wrapping.png"])


if __name__ == "__main__":
    unittest.main()
