import unittest

from src.sort_utils import sort_promotions, sort_promotions_inside_gifts


def make_promo(start_date, discount_percentage):
    return {"startDate": start_date, "discountSetting": {"discountPercentage": discount_percentage}}


def make_gift(promos_by_field):
    gift = {"promotions": {}}
    for field, promos in promos_by_field.items():
        gift["promotions"][field] = [{"promotionalOffers": promos}]
    return gift


class TestSortPromotions(unittest.TestCase):
    def test_sorts_by_start_date(self):
        promos = [make_promo("2024-12-02T00:00:00.000Z", 0), make_promo("2024-12-01T00:00:00.000Z", 100)]
        sorted_promos = sort_promotions(promos)
        self.assertEqual(
            [p["startDate"] for p in sorted_promos],
            ["2024-12-01T00:00:00.000Z", "2024-12-02T00:00:00.000Z"],
        )

    def test_breaks_ties_with_discount_percentage(self):
        promos = [make_promo("2024-12-01T00:00:00.000Z", 100), make_promo("2024-12-01T00:00:00.000Z", 0)]
        sorted_promos = sort_promotions(promos)
        self.assertEqual([p["discountSetting"]["discountPercentage"] for p in sorted_promos], [0, 100])


class TestSortPromotionsInsideGifts(unittest.TestCase):
    def test_sorts_both_promotional_offer_fields(self):
        gift = make_gift(
            {
                "promotionalOffers": [make_promo("2024-12-02T00:00:00.000Z", 0), make_promo("2024-12-01T00:00:00.000Z", 0)],
                "upcomingPromotionalOffers": [make_promo("2024-12-04T00:00:00.000Z", 0), make_promo("2024-12-03T00:00:00.000Z", 0)],
            }
        )
        sort_promotions_inside_gifts([gift])
        self.assertEqual(gift["promotions"]["promotionalOffers"][0]["promotionalOffers"][0]["startDate"], "2024-12-01T00:00:00.000Z")
        self.assertEqual(gift["promotions"]["upcomingPromotionalOffers"][0]["promotionalOffers"][0]["startDate"], "2024-12-03T00:00:00.000Z")

    def test_ignores_gift_without_promotions(self):
        sort_promotions_inside_gifts([{"title": "No promotions"}])

    def test_ignores_gift_with_none_promotions(self):
        sort_promotions_inside_gifts([{"promotions": None}])

    def test_ignores_gift_with_empty_offer_list(self):
        sort_promotions_inside_gifts([{"promotions": {"promotionalOffers": []}}])


if __name__ == "__main__":
    unittest.main()
