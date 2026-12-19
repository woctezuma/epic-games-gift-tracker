from __future__ import annotations

from typing import Any, cast

from src.sort_utils import sort_promotions_inside_gifts

SORTING_FIELD = "urlSlug"
IDENTITY_FIELD = "title"


def sort_gifts(gifts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    sort_promotions_inside_gifts(gifts)
    return sorted(gifts, key=lambda x: x[SORTING_FIELD])


def is_the_same_gift(first_gift: dict[str, Any], second_gift: dict[str, Any]) -> bool:
    return cast(str, first_gift[IDENTITY_FIELD]) == cast(str, second_gift[IDENTITY_FIELD])


def is_among_gifts(gift: dict[str, Any], gifts: list[dict[str, Any]]) -> bool:
    return any(is_the_same_gift(gift, e) for e in gifts)
