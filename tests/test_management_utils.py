import unittest
from datetime import timedelta

from src.management_utils import smart_merge_of_gifts
from src.time_utils import THRESHOLD_IN_SECONDS, get_time_now


def isoformat_ago(seconds):
    return (get_time_now() - timedelta(seconds=seconds)).isoformat()


def make_gift(title, first_seen_date=None):
    gift = {"title": title, "urlSlug": f"{title}-slug", "promotions": {}}
    if first_seen_date is not None:
        gift["firstSeenDate"] = first_seen_date
    return gift


class TestSmartMergeOfGifts(unittest.TestCase):
    def test_copies_timestamp_when_gift_is_still_present(self):
        previous = [make_gift("A", first_seen_date="2024-12-01T00:00:00+00:00")]
        gifts = [make_gift("A")]
        smart_merge_of_gifts(gifts, previous)
        self.assertEqual(gifts[0]["firstSeenDate"], "2024-12-01T00:00:00+00:00")
        self.assertEqual(len(gifts), 1)

    def test_drops_missing_gift_when_reliable(self):
        previous = [make_gift("A", first_seen_date=isoformat_ago(THRESHOLD_IN_SECONDS + 60))]
        gifts = [make_gift("B")]
        smart_merge_of_gifts(gifts, previous)
        self.assertEqual([g["title"] for g in gifts], ["B"])

    def test_keeps_missing_gift_when_unreliable(self):
        previous = [make_gift("A", first_seen_date=isoformat_ago(60))]
        gifts = [make_gift("B")]
        smart_merge_of_gifts(gifts, previous)
        self.assertEqual([g["title"] for g in gifts], ["B", "A"])

    def test_keeps_missing_gift_without_timestamp(self):
        previous = [make_gift("A")]
        gifts = [make_gift("B")]
        smart_merge_of_gifts(gifts, previous)
        self.assertEqual([g["title"] for g in gifts], ["B", "A"])


if __name__ == "__main__":
    unittest.main()
