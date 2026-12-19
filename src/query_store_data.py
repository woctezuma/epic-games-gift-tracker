from __future__ import annotations

from typing import Any, Optional, cast

from src.api import send_get_request_to_api


def to_store_data(verbose: bool = True) -> dict[str, Any] | None:
    data = send_get_request_to_api(verbose=verbose)
    if data is None:
        return None
    try:
        store_data = cast(Optional[dict[str, Any]], data["data"]["Catalog"]["searchStore"])
    except (TypeError, KeyError):
        store_data = None
    return store_data
