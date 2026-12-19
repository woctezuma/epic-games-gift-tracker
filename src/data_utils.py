from __future__ import annotations

from typing import Any, cast

from src.json_utils import load_json_failsafe, save_json
from src.time_utils import add_timestamp_to_gifts

DATA_FOLDER = "data"
GIFT_DATA_FNAME = f"{DATA_FOLDER}/gift_data.json"
DISCORD_WEBHOOK_FNAME = f"{DATA_FOLDER}/discord_webhook.json"


def load_gifts() -> list[dict[str, Any]]:
    data = cast(list[dict[str, Any]], load_json_failsafe(GIFT_DATA_FNAME))
    add_timestamp_to_gifts(data)
    return data


def save_gifts(data: list[dict[str, Any]], prettify: bool = True) -> None:
    add_timestamp_to_gifts(data)
    save_json(data, GIFT_DATA_FNAME, prettify=prettify)


def load_discord_webhook() -> dict[str, Any]:
    return cast(dict[str, Any], load_json_failsafe(DISCORD_WEBHOOK_FNAME))
