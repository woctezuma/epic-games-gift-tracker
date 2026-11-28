# Epic Games Gift Tracker

This repository contains Python code to track upcoming gift wrappings on the Epic Games store (EGS).

![Illustration cover][img-cover]

## Requirements

-   Install the latest version of [Python 3.X][python-download-url].
-   Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

Run:
```bash
python update.py
```

Alternatively, schedule `update.bat` for frequent runs around the time of the reveal.

## Tests

Run:
```bash
python -m unittest discover -s tests -v
```

## Lint

Run:
```bash
pip install ruff
ruff check .
```

## References

- [`woctezuma/egs-15DaysofGames`][egs-15DaysofGames]
- [`woctezuma/epic-games-tracker`][epic-games-tracker]
- [`woctezuma/epic-games-promotion-tracker`][epic-games-promotion-tracker]

<!-- Definitions -->

[img-cover]: <https://github.com/woctezuma/epic-games-gift-tracker/wiki/img/cover.png>
[python-download-url]: <https://www.python.org/downloads/>
[egs-15DaysofGames]: <https://github.com/woctezuma/egs-15DaysofGames>
[epic-games-tracker]: <https://github.com/woctezuma/epic-games-tracker>
[epic-games-promotion-tracker]: <https://github.com/woctezuma/epic-games-promotion-tracker>
