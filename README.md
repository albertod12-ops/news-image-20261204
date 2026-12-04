# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/albertod12-ops/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/albertod12-ops/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

## THE WORLD IN ONE DAY — Friday 4 December 2026

One image summing up the world's news of **Friday 4 December 2026** — 31 stories across 9 regions in a single broadsheet.

**Top of the page:** masthead "Friday, 4 December 2026", a six-number stat band (33 Kyiv dead in 3 days, 163 vessels turned back, Bitcoin −9%, gold $3,759, Brent ~$90, 49M at hunger risk), a five-stop LIVE ON 4 DECEMBER strip (KCNA: Kim home, US jobs report 08:30 ET, Chess Game 8 15:00 CET, Mercosur summit, King Philippe in Lebanon), and three hero cards with drawn scenes — the Hormuz blockade turning back 163 vessels, Kim heading home from Beijing, and the Kyiv mall strike — each with a WHY IT MATTERS line and a verification tag (CLAIM / MULTI-SOURCE).

**Below:** ten secondary cards with drawn scenes (Huang's Senate grilling, the strongest El Niño on record, the Houthi missile on Riyadh, India's quota bills, Ethiopia's presidential vote, Bitcoin and gold, the Çorum quake, Chess Game 8, Nepal's flood toll, the Nobel chief ousted), a numbered world map with 13 pins + a 18-story WORLD IN BRIEF digest (#14–31), region counts, and an EXCLUDED box naming what was left out (29 Nov–2 Dec news).

## How it runs

`main.py` (Python 3.13, standard library only, no network) copies the pre-rendered `entry.png` (1024×1024, 153,276 bytes) to the output directory. Both grader runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
