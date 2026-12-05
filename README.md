# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/albertod12-ops/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/albertod12-ops/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

## THE WORLD IN ONE DAY — Friday 4 December 2026

One image summing up the world's news of **Friday 4 December 2026** — 38 stories across 9 regions in a single broadsheet.

**Top of the page:** masthead "Friday 4 December 2026", a big red "38 stories" count, a six-item ticker (Kyiv mourns 13, Papua toll hits 62, Woolworths 14M hack & court loss, KOSPI −5.01%, RBI hikes to 6%, US jobs 13:30 UTC), a six-number colour-coded stat band, and three hero cards with realistic illustrations — Kyiv mourning 13, Papua unrest at 62 dead, and the Woolworths 14M-user breach and court loss — each with a WHY IT MATTERS line and a verification tag (CONFIRMED / OFFICIAL).

**Below:** a UTC timeline of the day, nine secondary cards with realistic illustrations (KOSPI candlestick rout, RBI gauge, Hormuz tanker claims, González coming home, the Paris shadow-fleet meeting, Gambia's eve-of-vote silence, the US jobs print, Sydney's 40°C heat, Chess Game 9), a numbered world map with 12 colour-coded pins (red 1–3 hero, green 4–12, blue 13–38 briefs) + a 26-story brief digest (#13–38, country names bolded), and a DATE CHECK box naming what was deliberately left out because it was not Friday news.

Every numbered story happened or was first reported on Friday 4 December 2026 (UTC), verified against the news sources of the day. Illustrations are AI-generated, not photos.

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the pre-rendered `entry.png` (1024×1024, 194,351 bytes) to the output directory. Both grader runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
