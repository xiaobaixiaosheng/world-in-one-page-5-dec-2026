# world-in-one-page-5-dec-2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/xiaobaixiaosheng/world-in-one-page-5-dec-2026/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/xiaobaixiaosheng/world-in-one-page-5-dec-2026/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Saturday 5 December 2026's world news on one page. A broadsheet front page
drawn entirely in code: the lead story, a dot-matrix world map with every
story pinned to where it happened, twelve story cards, the day's market
close and an hour-by-hour UTC timeline.

Everything on the page is drawn by `build_png.py` with Pillow — the
firing-squad scene, the continents, the type. No stock art, no downloaded
images, no fonts beyond the ones a Windows box ships.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies `entry.png` to `/output/entry.png`. No network, no clock,
no randomness — two runs write the same bytes.

To redraw the page from scratch:

```sh
python3 build_png.py
```

## Sources

Reuters, AP, Al Jazeera, IAEA, CCTV and national election commissions,
as published on 5 December 2026.

---

<sub>Entered on [make.fun](https://make.fun/?ref=j99ppwf8&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
