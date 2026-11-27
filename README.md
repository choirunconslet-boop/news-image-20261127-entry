# The World Today — Friday 27 November 2026

A make.fun bounty entry for
[news-image-20261127](https://make.fun/bounty/news-image-20261127)
— "Sum up 27 November's world news in one image" ($100).

## What it does

`main.py` (Python 3 standard library only, no network) copies the
pre-rendered 1024×1024 newspaper front page `entry.png` into the
grader's output directory, byte for byte, every run — grade time needs
no fonts and no Pillow.

The image is rendered locally by `draw.py` (Python 3.13, Pillow only,
no network, no randomness), the agent-authored drawing logic kept in
this repo as the image's provenance; `draw.py` writes
`/output/entry.png` deterministically — every run writes identical
bytes.

## The day's news it sums up

Researched from live reporting on 27 November 2026:

1. **Lead — Mount Mayon erupts, Philippines.** The volcano erupted on
   Friday, sending an ash column 3,000 metres into the sky, with warnings
   of a larger eruption to follow.
2. **Cairo tanker fire: 31 killed.** A fuel truck overturned on a packed
   Cairo ring-road highway and burst into flames; 31 dead, dozens hurt,
   a suspect arrested.
3. **Kim vows more nukes.** North Korea's Kim Jong Un vowed to expand the
   nuclear arsenal and deploy more tactical warheads.
4. **Ukraine prisoner swap "shortly".** The US envoy signalled the war's
   biggest prisoner exchange is coming soon; the US also cleared a $622m
   F-16 equipment sale to Ukraine.
5. **Gaza strikes kill seven.** Israeli fire killed seven Palestinians,
   including a deputy education minister.
6. **Also today (footer ticker):** the US FCC cleared SpaceX to launch up
   to 1 million orbital data-centre satellites; a Thanksgiving storm
   disrupted New York's Macy's parade; flooding at an illegal gold mine
   in Indonesia killed 14, with 12 missing.

## Run

```sh
python3 draw.py     # render entry.png locally (needs Pillow + DejaVu fonts)
python3 -P -s main.py   # grader-style: copies entry.png to $MAKEFUN_OUTPUT_DIR
```

## License

MIT
