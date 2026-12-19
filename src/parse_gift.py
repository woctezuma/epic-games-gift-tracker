from __future__ import annotations

from typing import Any, cast

MAX_LENGTH = 200
MAIN_FIELDS = ["title", "urlSlug"]
IMAGE_FIELD = "keyImages"
ATTRIBUTE_FIELD = "customAttributes"
PRODUCT_SLUG_FIELD = "productSlug"
GIFT_WRAPPING_IMAGE_FIELD = "VaultClosed"


def is_dummy_entry(str_value: str | None) -> bool:
    return str_value is None or len(str_value) == 0 or str_value == "[]"


def is_still_wrapped(gift: dict[str, Any]) -> bool:
    product_slug = gift.get(PRODUCT_SLUG_FIELD)
    return is_dummy_entry(product_slug)


def parse_meta_data(gift: dict[str, Any], max_length: int = MAX_LENGTH) -> dict[str, str]:
    return {
        field: cast(str, gift[field][:max_length])
        for field in MAIN_FIELDS
        if not is_dummy_entry(gift.get(field))
    }


def parse_key_images(gift: dict[str, Any]) -> dict[str, str]:
    image_data = cast(list[dict[str, str]], gift[IMAGE_FIELD])
    return {e["type"]: e["url"] for e in image_data}


def parse_custom_attributes(gift: dict[str, Any]) -> dict[str, str]:
    attribute_data = cast(list[dict[str, Any]], gift[ATTRIBUTE_FIELD])
    return {
        cast(str, e["key"]): cast(str, e["value"])
        for e in attribute_data
        if not is_dummy_entry(e["value"])
    }


def parse_gift_wrapping_image_url(gift: dict[str, Any]) -> str | None:
    key_images = parse_key_images(gift)
    return key_images.get(GIFT_WRAPPING_IMAGE_FIELD)


def get_image_urls_of_all_wrappings(gifts: list[dict[str, Any]]) -> list[str | None]:
    return [parse_gift_wrapping_image_url(gift) for gift in gifts]


def get_image_urls_of_intact_wrappings(gifts: list[dict[str, Any]]) -> list[str | None]:
    intact_wrappings = [gift for gift in gifts if is_still_wrapped(gift)]
    return get_image_urls_of_all_wrappings(intact_wrappings)
