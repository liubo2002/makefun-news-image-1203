# Sum up 3 December's world news in one image

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/liubo2002/makefun-news-image-1203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/liubo2002/makefun-news-image-1203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page front page summing up Thursday 3 December 2026: a tanker burning in
the Strait of Hormuz leads, with Kyiv's third day of strikes alongside, and
the record El Niño, the Nvidia Senate hearing, Bitcoin's 12% plunge and
Gaza's flooded tent camps below.

The image is rendered by `make_image.py` (Pillow, data-driven: the day's
stories sit at the top of the file) into `entry.png` (1024×1024). The entry
program copies that image to `/output/entry.png`.

## Run

```sh
python3 make_image.py            # renders entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```

Built with an AI coding agent for [make.fun](https://make.fun/r/3dypg9cb).
