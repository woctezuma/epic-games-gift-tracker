from __future__ import annotations

from typing import Any, cast


def get_total_num_store_elements(store_data: dict[str, Any]) -> int:
    return cast(int, store_data["paging"]["total"])


def get_store_elements(store_data: dict[str, Any]) -> list[dict[str, Any]]:
    return cast(list[dict[str, Any]], store_data["elements"])
