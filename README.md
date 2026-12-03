# THE WORLD TODAY — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/oraybora-source/news-image-20261203-v1/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/oraybora-source/news-image-20261203-v1/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of Thursday, 3 December 2026:
**peace talks advance while war kills, and science flies by.**

## The front page

- **Lead:** Witkoff and Kushner brief the Senate on the Russia–Ukraine peace
  talks; Kushner calls progress "very positive" (Reuters).
- **Second lead:** 24 killed in Russian strikes across Ukraine; the German
  embassy in Kyiv is damaged.
- **Third lead:** NASA's Europa Clipper swings past Earth (closest approach
  20:14 GMT, ~3,200 km) on its way to Jupiter.
- **10 more stories** as cards, **19 more** in MORE STORIES — **32 in all**,
  across 9 zones (N. America 7, S. America 2, Europe 6, Africa 4, M. East 2,
  Asia 5, Oceania 2, Space 2, Global 2), plus a world map with 32 numbered
  pins and a DATE CHECK box listing big stories that are *not* from 3 December
  (Buffett and Caine died 1 Dec; the Alaska and Mexico quakes were 30 Nov).

## How it was made

`generate.py` (Python 3, Pillow) draws the whole page: masthead, heroes,
cards with flat drawn thumbnails, big-number and region strips, the map, the
MORE STORIES list, and DATE CHECK. Every text element is measured against
its slot; the script fails loudly on overflow instead of clipping.

The three hero illustrations (`assets/`) were generated inside the build
session as flat editorial illustrations — the Capitol, the Kyiv skyline at
dusk, and the Europa Clipper above Earth. No text is drawn inside any image;
all type is set by the program. The ten card thumbnails are drawn by the
program itself.

Reproduce the image:

```sh
python3 generate.py entry.png
```

Run it twice and the bytes are identical (SHA-256 checked in the build log).

## Date discipline

Every story was dated from a primary source dated 3 December 2026; 34
candidate stories were dropped after proving they belonged to other days,
and 15 more for unverifiable dates. The full record — selection, per-story
facts and sources, and everything dropped and why — is in `docs/research/`.

## Entry

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. The image is 1024×1024 PNG, under the 1 MiB gate limit.

License: MIT. See `LICENSE`.
