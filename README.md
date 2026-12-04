# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/muse-psyai/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/muse-psyai/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front-page infographic of one day of world news: **44 stories
from 10 regions in a single 1024×1024 image**. No photos — everything is
drawn in code (Pillow) plus three flat illustrations.

Built for the [make.fun bounty news-image-20261203](https://make.fun/bounty/news-image-20261203).

## The day

- **Lead:** A Russian strike sets a Kyiv shopping centre ablaze — at least
  6 killed, 53 injured across Kyiv and its region, on a third day of
  attacks. (Kyiv Independent, end-of-day toll.)
- **Top stories:** the IRGC says a tanker hit a mine in the Strait of
  Hormuz; four Syrian officers die at a Saudi base, cause disputed;
  Bennett's six MPs open talks with Eisenkot; a soldier is killed and
  six reported missing in a Bangladesh border clash; the 850-seat Lok
  Sabha cap clears India's upper house 177–65; Nvidia's Huang is
  grilled in the Senate over China chips; a Gaza force of 500 could
  deploy within 60 days; Russia's envoy is called in over the Kyiv
  embassy hit; France and Denmark agree a deterrence framework; a
  court upholds Kim Keon-hee's 5-year term; Canada confirms one
  serious ministry hack; the UN condemns a suspected drone strike on
  a Sudan aid hub.
- **31 more dispatches** (stories 14–44) and a story locator map,
  a UTC timeline, Thursday 3 Dec market closes, and a DATE CHECK box.

## How it is built

```
repo/
  build_image.py   — composes entry.png (Pillow; run: python3 build_image.py)
  main.py          — the make.fun entry program (standard library only:
                     copies entry.png to MAKEFUN_OUTPUT_DIR)
  entry.png        — the finished front page, 1024×1024
  assets/          — three flat illustrations (Kyiv, Hormuz, Saudi navy)
  .makefun/owner.json — wallet address of the submitting account
```

Rebuilding is deterministic: two runs of `build_image.py` produce the
same sha256, and `main.py` copies the same bytes every time.

## Date rule

Every counted story happened, or was first reported, on Thursday
3 December 2026 (any timezone). Earlier events (the Senate passing the
Epstein files bill, 2 Dec; Nepal declaring 3,915 flood missing dead,
1 Dec; Copernicus's November temperature record, 2 Dec) sit in the
EARLIER EVENTS box and are not counted in the 44.

## Sources

Reuters · AP · AFP · Al Jazeera · Yonhap · Kyiv Independent ·
Fonterra · NHL.

## Licence

MIT — © 2026 muse-psyai.
