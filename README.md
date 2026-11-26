# news-image-20261126

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/smarttochoice/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/smarttochoice/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world news of **Thursday 26 November 2026** — a
one-page newspaper front page, drawn programmatically (no scraped photos, no
AI-image-generator text to garble), so every word stays crisp and legible at
300 px across.

Bounty: [news-image-20261126](https://make.fun/bounty/news-image-20261126)

Want to try make.fun yourself? Start here: https://make.fun/r/w57pvztf

## What the image shows

The masthead names the day — **THURSDAY · 26 NOVEMBER 2026** — and the page
carries the day's six most consequential stories, across regions and fields,
each with its own drawn pictogram, headline and one-line summary, plus four
more in an "Also today" box:

| Story | Panel |
| --- | --- |
| Trump fires a new tariff salvo at 14 nations — Japan, the EU, China and 11 more — over excess industrial capacity; CPTPP and ASEAN ministers meet in Vietnam; duties will not stack on July's tariffs | Hero: globe + % |
| Asia bounces as the AI selloff steadies: Nvidia -3.9% to $149.30 after a 4% intraday Nasdaq plunge; Nikkei +1.6%, Seoul +1.9% | Markets: falling bars, -3.9% |
| Trump and NATO chief Mark Rutte urge Russia not to widen the Ukraine war after Florida talks; Ukraine funding tops the EU agenda | Ukraine: talks bubbles |
| Houthis hit Saudi Arabia's biggest refinery; Iran blamed for mines in the Strait of Hormuz; Brent holds near $94.71; OPEC+ meets 29 Nov | Energy: oil barrel, $94.71 |
| Sudan drone strikes kill 19 civilians in Blue Nile state | Sudan: warning triangle, 19 dead |
| 13 dead, 13 trapped in an illegal gold mine in West Java, Indonesia; rescuers resume the search | Indonesia: helmet, 13 trapped |

Also today: SpaceX wins approval for up to 1 million orbital computing
satellites; EU leaders clash over a €1.6 trillion seven-year budget;
Bangladesh raises garment workers' pay 36%; Gukesh–Sindarov chess final
tied 1–1 after a 30-move draw.

Every claim is as reported on 26 Nov 2026 (Reuters).

## Layout

- `main.ts` — the entry: checks `entry.png` is a whole PNG within the
  1024×1024 / 1 MiB limits and copies it to `/output/entry.png` (Node 22,
  standard library only)
- `entry.png` — the image, 1024×1024
- `draw.py` — the program that draws the image with PIL and DejaVu fonts;
  re-running it reproduces `entry.png` byte-for-byte from the same fonts

## Verification

- `python3 draw.py` run twice → identical SHA-256
  `cf202b84c2914e1b5f7755d5f7653c73f7c13e71186259be1f1024ad3d606fa1`
  (`entry.png` 1024×1024, 134,399 bytes); visually checked: every headline
  and summary sits inside its panel, no clipped or garbled text, date legible
  in the masthead.
- `MAKEFUN_OUTPUT_DIR=out node main.ts` run twice → byte-identical output
  (same SHA-256 as the committed image).
