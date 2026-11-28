from datetime import timedelta
import unittest

from src.time_utils import (
    THRESHOLD_IN_SECONDS,
    add_timestamp_to_gifts,
    copy_timestamps,
    get_duration_since_first_seen,
    get_time_now,
    is_a_reliable_gift,
)


def isoformat_ago(seconds):
    return (get_time_now() - timedelta(seconds=seconds)).isoformat()


class TestAddTimestampToGifts(unittest.TestCase):
    def test_adds_timestamp_when_missing(self):
        gifts = [{"title": "A"}]
        add_timestamp_to_gifts(gifts)
        self.assertIn("firstSeenDate", gifts[0])

    def test_preserves_existing_timestamp(self):
        gifts = [{"title": "A", "firstSeenDate": "2024-12-01T00:00:00+00:00"}]
        add_timestamp_to_gifts(gifts)
        self.assertEqual(gifts[0]["firstSeenDate"], "2024-12-01T00:00:00+00:00")


class TestGetDurationSinceFirstSeen(unittest.TestCase):
    def test_missing_timestamp_returns_zero(self):
        self.assertEqual(get_duration_since_first_seen({"title": "A"}), 0.0)

    def test_past_timestamp_returns_positive_duration(self):
        gift = {"firstSeenDate": isoformat_ago(7200)}
        duration = get_duration_since_first_seen(gift)
        self.assertGreater(duration, 7000)
        self.assertLess(duration, 7400)


class TestIsAReliableGift(unittest.TestCase):
    def test_old_gift_is_reliable(self):
        gift = {"firstSeenDate": isoformat_ago(THRESHOLD_IN_SECONDS + 60)}
        self.assertTrue(is_a_reliable_gift(gift))

    def test_recent_gift_is_not_reliable(self):
        gift = {"firstSeenDate": isoformat_ago(60)}
        self.assertFalse(is_a_reliable_gift(gift))

    def test_gift_without_timestamp_is_not_reliable(self):
        self.assertFalse(is_a_reliable_gift({"title": "A"}))


class TestCopyTimestamps(unittest.TestCase):
    def test_copies_to_matching_gift_only(self):
        source = {"title": "A", "firstSeenDate": "2024-12-01T00:00:00+00:00"}
        destination = [{"title": "A", "urlSlug": "a"}, {"title": "B", "urlSlug": "b"}]
        copy_timestamps(source, destination)
        self.assertEqual(destination[0]["firstSeenDate"], "2024-12-01T00:00:00+00:00")
        self.assertNotIn("firstSeenDate", destination[1])

    def test_noop_when_source_has_no_timestamp(self):
        source = {"title": "A"}
        destination = [{"title": "A", "urlSlug": "a"}]
        copy_timestamps(source, destination)
        self.assertNotIn("firstSeenDate", destination[0])


if __name__ == "__main__":
    unittest.main()
