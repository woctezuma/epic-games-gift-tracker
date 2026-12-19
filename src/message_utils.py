from __future__ import annotations

from typing import Any

from src.formatting_utils import concatenate_items, concatenate_values
from src.parse_gift import parse_custom_attributes, parse_key_images, parse_meta_data
from src.webhook_utils import to_discord_header


def to_message(gift: dict[str, Any], webhook_keyword: str | None = None) -> str:
    header = to_discord_header(webhook_keyword)

    meta_data = parse_meta_data(gift)
    key_images = parse_key_images(gift)
    custom_attributes = parse_custom_attributes(gift)

    message = header + concatenate_items(meta_data | custom_attributes) + concatenate_values(key_images)

    return message
