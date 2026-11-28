import unittest

from src.comparison_utils import is_among_gifts, is_the_same_gift, sort_gifts


def make_gift(title, url_slug):
    return {"title": title, "urlSlug": url_slug, "promotions": {}}


class TestSortGifts(unittest.TestCase):
    def test_sorts_by_url_slug(self):
        gifts = [make_gift("B", "b-slug"), make_gift("A", "a-slug")]
        sorted_gifts = sort_gifts(gifts)
        self.assertEqual([g["urlSlug"] for g in sorted_gifts], ["a-slug", "b-slug"])


class TestIsTheSameGift(unittest.TestCase):
    def test_same_title(self):
        self.assertTrue(is_the_same_gift(make_gift("Game", "slug-1"), make_gift("Game", "slug-2")))

    def test_different_title(self):
        self.assertFalse(is_the_same_gift(make_gift("Game A", "slug"), make_gift("Game B", "slug")))


class TestIsAmongGifts(unittest.TestCase):
    def test_present(self):
        gifts = [make_gift("A", "a"), make_gift("B", "b")]
        self.assertTrue(is_among_gifts(make_gift("B", "other-slug"), gifts))

    def test_absent(self):
        gifts = [make_gift("A", "a")]
        self.assertFalse(is_among_gifts(make_gift("C", "c"), gifts))

    def test_empty_list(self):
        self.assertFalse(is_among_gifts(make_gift("A", "a"), []))


if __name__ == "__main__":
    unittest.main()
