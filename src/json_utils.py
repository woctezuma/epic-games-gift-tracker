from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_json(fname: str | Path) -> Any:
    with open(fname, encoding="utf8") as file:
        data = json.load(file)
    return data


def load_json_failsafe(fname: str | Path) -> Any:
    try:
        data = load_json(fname)
    except FileNotFoundError:
        data = {}
    return data


def save_json(data: Any, fname: str | Path, prettify: bool = False) -> None:
    Path(fname).parent.mkdir(parents=True, exist_ok=True)

    with open(fname, "w", encoding="utf8") as file:
        if prettify:
            json.dump(data, file, indent=2, sort_keys=True)
        else:
            json.dump(data, file)
