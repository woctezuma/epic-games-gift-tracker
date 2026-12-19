from __future__ import annotations

from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")


def unique(data: Iterable[T]) -> list[T]:
    # Return a list of unique elements, preserving order.
    unique_data: list[T] = []
    for element in data:
        if element not in unique_data:
            unique_data.append(element)
    return unique_data
