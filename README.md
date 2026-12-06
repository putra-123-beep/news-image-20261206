# The World in One Day — Sunday 6 December 2026

A single front page summing up Sunday 6 December 2026's world news in
one 1024×1024 image, built from 40 date-checked stories. Entry for the
make.fun competition "Sum up 6 December's world news in one image"
(free entry, $100 pot, 50 places).

## What's on the page

- **40 stories from 11 regions**: 3 heroes with why-it-matters lines,
  6 mini scenes, and 31 grid one-liners, every story with its source.
- A **big-number strip**: 8 hostages killed at Reko Diq, 5 tankers Iran
  says exploded in Hormuz, Barrow on 49.9% in Gambia's count, 1.5m
  under-16 accounts deleted in Australia, Bitcoin at $43,793.
- A **world map** with dots 1–9 marking the drawn scenes.
- A **date-check box** naming the big stories deliberately left out
  because they belong to other days (Gaia's star map, 2 Dec; henna's
  UNESCO listing, 3 Dec; the Bali $194bn forum, 3–4 Dec; the Fujian
  tunnel fire, 5 Dec).

## Files

- `main.py` — entrypoint; copies `entry.png` byte for byte into
  `MAKEFUN_OUTPUT_DIR`.
- `generate.py` — deterministic Pillow renderer; rebuilds `entry.png`
  from `stories.json`.
- `stories.json` — the 40 stories, big numbers, and date-check text.
- `entry.png` — the finished front page (1024×1024, under 1 MiB).

## Run

```sh
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py   # writes entry.png
python3 generate.py                                   # rebuilds entry.png
```

Running either twice produces byte-identical output.

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/putra-123-beep/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/putra-123-beep/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
