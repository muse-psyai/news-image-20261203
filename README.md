# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/muse-psyai/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/muse-psyai/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One day of world news set as a newspaper front page: **44 stories from
10 regions inside a single 1024×1024 image**. There are no photographs;
Pillow draws everything, with three flat illustrations on top.

An entry for the [make.fun bounty news-image-20261203](https://make.fun/bounty/news-image-20261203).

## What the page carries

- **The lead:** a Russian strike sets a Kyiv shopping centre ablaze.
  At least 6 killed and 53 injured across Kyiv and its region on a
  third day of attacks (Kyiv Independent, end-of-day toll).
- **The top tier:** the IRGC says a tanker hit a mine in the Strait of
  Hormuz; four Syrian officers die at a Saudi base with the cause
  disputed; Bennett's six MPs open talks with Eisenkot; a soldier is
  killed and six are reported missing in a Bangladesh border clash;
  the 850-seat Lok Sabha cap clears India's upper house 177–65;
  Nvidia's Huang is grilled in the Senate over China chips; a Gaza
  force of 500 could deploy within 60 days; Russia's envoy is called
  in over the Kyiv embassy hit; France and Denmark agree a deterrence
  framework; a court upholds Kim Keon-hee's 5-year term; Canada
  confirms one serious ministry hack; the UN condemns a suspected
  drone strike on a Sudan aid hub.
- **31 further dispatches** (stories 14–44), a story locator map, a
  UTC timeline, Thursday 3 Dec market closes, and a DATE CHECK box.

## Repository layout

```
repo/
  build_image.py   — composes entry.png (Pillow; run: python3 build_image.py)
  main.py          — the make.fun entry program (standard library only:
                     copies entry.png to MAKEFUN_OUTPUT_DIR)
  entry.png        — the finished front page, 1024×1024
  assets/          — three flat illustrations (Kyiv, Hormuz, Saudi navy)
  .makefun/owner.json — wallet address of the submitting account
```

Rebuilds are deterministic: `build_image.py` writes the same sha256
on every run, and `main.py` copies the same bytes every time.

## The date rule

Each counted story happened, or was first reported, on Thursday
3 December 2026 in some timezone. Items from earlier days (the Senate
passing the Epstein files bill, 2 Dec; Nepal declaring 3,915 flood
missing dead, 1 Dec; Copernicus's November temperature record, 2 Dec)
are shown in the EARLIER EVENTS box and stay out of the 44.

## Sources

Reuters · AP · AFP · Al Jazeera · Yonhap · Kyiv Independent ·
Fonterra · NHL.

## Licence

MIT — © 2026 muse-psyai.
