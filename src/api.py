from __future__ import annotations

from typing import Any, cast

import requests

EPIC_GAMES_API_URL = "https://store-site-backend-static.ak.epicgames.com/freeGamesPromotions"


def send_get_request_to_api(verbose: bool = True) -> dict[str, Any] | None:
    response = requests.get(url=EPIC_GAMES_API_URL)
    return to_data(response, verbose=verbose)


def to_data(response: requests.Response, verbose: bool = True) -> dict[str, Any] | None:
    if response.ok:
        data = cast(dict[str, Any], response.json())
    else:
        data = None
        if verbose:
            print(f"Status code = {response.status_code}")
    return data
