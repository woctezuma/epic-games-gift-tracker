from __future__ import annotations

from typing import Optional, cast

import requests

from src.data_utils import load_discord_webhook

DISCORD_API_URL = "https://discord.com/api/webhooks/"


def get_webhook_id(webhook_keyword: str = "id") -> str | None:
    webhook = load_discord_webhook()
    return cast(Optional[str], webhook.get(webhook_keyword))


def get_webhook_url(webhook_id: str) -> str:
    return f"{DISCORD_API_URL}{webhook_id}"


def post_message_to_discord(message: str, webhook_id: str | None) -> requests.Response | None:
    if webhook_id is None or len(message) == 0:
        response = None
    else:
        json_data = {"content": message}
        response = requests.post(url=get_webhook_url(webhook_id), json=json_data)

    return response


def post_message_to_discord_using_keyword(message: str, webhook_keyword: str) -> requests.Response | None:
    return post_message_to_discord(message, get_webhook_id(webhook_keyword))
