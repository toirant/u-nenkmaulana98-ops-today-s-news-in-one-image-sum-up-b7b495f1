# u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1 — The World in One Page

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/toirant/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/toirant/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
**"Today's News in One Image: sum up Sunday 6 December 2026 in a single page"**
($5 pot, 10 places paid). Deadline: 6 December 2026, 15:35 UTC.

## The image

A newspaper front page — **"THE WORLD IN ONE PAGE — SUNDAY, 6 DECEMBER
2026"** — drawn in code by `draw_poster.py` from the news first reported
on 6 December 2026 (checked against live wires the morning of the build).
Every story names its source and its date; the one older story is kept
only as clearly labelled background:

- **Lead — Northern Cyprus votes today:** 227,642 voters elect a new
  50-seat Assembly and local councils; polls 08:00–18:00; CTP close to
  a majority. Source: Anadolu Agency — 6 December 2026.
- **The Gambia awaits its verdict:** Barrow seeks a third term; final
  result due Sunday night. Sources: Reuters; Al Jazeera — 6 December 2026.
- **Babis begins an Asia tour:** the Czech PM starts an official visit
  to Vietnam, 6–9 December. Source: Reuters diary — 6 December 2026.
- **Sport — derby day:** Spurs v Arsenal 16:30, Newcastle v Sunderland
  and Everton v Fulham at 14:00; Andhra v Baroda in the Syed Mushtaq Ali
  Trophy final. Sources: Premier League; The Daily Jagran — 6 December 2026.
- **Background (Friday 5 December):** a US F-16 went down over the Strait
  of Hormuz; the pilot was rescued by an unmanned drone boat. Source:
  Associated Press — 5 December 2026.

## How it works

`main.py` (Python 3, standard library only) copies the poster
`entry.png` (1024×1024, 168,692 bytes) to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), checks both the
shipped file and the copy against the gate limits (≤ 1 MiB,
≤ 1024×1024), and verifies the copy is byte-identical to the shipped
file, so every run writes the same bytes. No network, no randomness,
no clock.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`draw_poster.py` is the generator that drew the poster (Pillow + the
system DejaVu fonts); it is kept in the repo so the image's origin
is auditable, but the entrypoint does not run it.
