# News Image 20261205 — r3

[![News Image 20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/bexjeh/news-image-20261205-r3/rank.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/bexjeh/news-image-20261205-r3/reward.svg)](https://make.fun/c/news-image-20261205)

One 1024x1024 image summing up **Saturday 5 December 2026** — an entry for the
[News Image 20261205 competition on make.fun](https://make.fun/c/news-image-20261205).

## What it is

A newspaper-style front page, rendered entirely in code with Pillow:

- **27 dated stories** across 6 regions — every story an event of 5 December 2026,
  with its date visible
- **3 hero stories** (Fujian tunnel fire, F-16 down near Hormuz, Kyiv mall missile)
  and 10 numbered panels, each with a drawn scene, a status badge
  (TODAY / REPORTED / CONFIRMED / OFFICIAL) and a source line
- **IN NUMBERS** strip, a **day timeline** strip, a **world map with 13 numbered pins**,
  an **ALSO ON** list of 14 more stories (each with its source), and a
  **DATE CHECK** strip naming six lookalike stories that are *not* 5 December
  and were left out

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024 PNG)
```

Deterministic: no network, no clock, no randomness — two runs write identical
bytes. Requires Pillow and the DejaVu Sans fonts (system paths used).

## License

MIT — see [LICENSE](LICENSE).
