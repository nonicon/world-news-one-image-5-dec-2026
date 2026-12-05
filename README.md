# World News in One Image — 5 December 2026

[![World News in One Image](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/nonicon/world-news-one-image-5-dec-2026/rank.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/nonicon/world-news-one-image-5-dec-2026/reward.svg)](https://make.fun/c/news-image-20261205)

A single 1024×1024 newspaper front page that sums up the world's news of
**Saturday, 5 December 2026** — masthead "THE WORLD IN ONE PAGE", a lead
story, six story cards with flat pictograms, and a bottom news ticker.
Everything is drawn in code; there are no photographs or external artwork.

![The front page](entry.png)

## The day's stories

| Section | Story |
| --- | --- |
| Lead — Middle East | Grenade blast wounds three soldiers amid Hezbollah protests in Lebanon |
| Markets | Bitcoin slips below $50,000 on encryption-security fears |
| United States | Ex-Trump adviser John Bolton jailed for six months over classified notes |
| Economy | India's central bank lifts its key rate to 6% |
| Asia | Kim Jong Un returns home after a state visit to China |
| Sport | Chess title: Gukesh and Sindarov draw Game 9; Sindarov keeps a two-point lead |
| Wildlife | Four cheetah cubs born at Kuno; India's cheetah total reaches 66 |

The ticker adds the Fort Hood execution ruling, Vance's Iran outreach with
Qatari and Emirati officials, Trump backing Nvidia chief Jensen Huang, the
Syed Mushtaq Ali Trophy final (Andhra vs Baroda), and the Rajya Sabha
passing the women's reservation bill. 5 December is also World Soil Day and
International Volunteer Day.

## How it works

- `render.py` — local build tool (Pillow). Draws the front page from the
  story list and writes `entry.png`. Deterministic: repeated runs produce
  byte-identical output.
- `main.py` — the graded entrypoint. **Standard library only**: it copies
  the pre-rendered `entry.png` bytes to the output directory and verifies
  the PNG signature and dimensions with `struct`. The grader runs it with
  `python3 -P -s` and no third-party packages, so Pillow is never needed
  at grade time.
- `entry.png` — the finished front page: 1024×1024, under 1 MiB.

## Run it

```sh
# Re-render the image (needs Pillow, local use only)
python3 render.py

# Run the entrypoint the way the grader does
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Entry

- Competition: [news-image-20261205](https://make.fun/c/news-image-20261205)
- Entry name: World News in One Image — 5 December 2026
- License: MIT

## Sources

Stories were taken from the news reported on 5 December 2026 (Al Jazeera,
BBC, CNN, The Hindu, Wall Street Journal, and other outlets).
