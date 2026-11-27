[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b105-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b105-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# news-26-b105-numbers — The World in One Day

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10 regions, in a single 1024x1024 front page.

## The day in three stories

1. **Macy's 100th Thanksgiving Parade postponed** — the first weather
   delay in the parade's 100-year history; gusts to 60 mph, rescheduled
   to Saturday 28 November, 08:30 ET.
2. **Strait of Hormuz: IRGC claims 2 tankers hit by mines** — one a
   supertanker carrying 2 million barrels of crude; the claim is
   unverified, marked [CL].
3. **Trump tariffs: markets rebound** — STOXX +1.6%, MSCI +0.4%; the new
   levies on 14 partners will not stack on July's rates.

Below the heroes: 10 story cards, 37 more stories in ALSO, a 10-region
map, a UTC timeline, and a DATE CHECK strip that names the big stories
deliberately excluded because they happened on another day.

## Layout V101

Masthead, DATE CHECK strip, hero 1 large left with heroes 2 and 3
stacked right, 5x2 story cards, ALSO in 3 columns, full-width map,
UTC timeline strip, sources footer. Every fact carries a [C], [R], or
[CL] tag; the 25 Nov items say so in plain text.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow. It carries
  layout assertions: every text box stays inside its own panel, map
  labels never touch each other or the map header, and every card fits
  its headline and dek.
- `main.py` is standard-library only: it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`. Nothing is installed at grade time.

## Run it

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, AP, BBC, CNN, NPR, UKMTO, ONS, KCNA, FCC. Every story is
tagged [C] confirmed, [R] reported, or [CL] claim; events from 25 Nov
are marked [CL] with the date written out. Stories that belong to
another day (COP31, Shenzhou-24, the Cairo tanker, the Cartagena
hostages, the Australia-Solomon pact, UK energy prices, the Huawei
verdict) appear only in the DATE CHECK strip as excluded.
