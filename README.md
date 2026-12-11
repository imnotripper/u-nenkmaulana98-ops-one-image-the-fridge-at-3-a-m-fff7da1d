[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/imnotripper/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/imnotripper/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)

# One Image: The Fridge at 3 A.M. — The Leftovers Tribunal

Entry for the [make.fun bounty](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d):
one PNG of a fridge's secret 3 a.m. night life.

![entry](entry.png)

A bite is missing from the cake. At 3:00 A.M. the milk stands guard
in sunglasses, three eggs sit as jury (one holding the gavel), and a
bench of leftovers — pizza, noodles, cheese, pickles — glares from
the shelf below while the sweating cake pleads *"wasn't me!"* next to
a frosting-smeared fork and a trail of crumbs.

## How it is built

`main.py` draws the scene deterministically with PIL (Pillow) and the
DejaVu fonts (`python3 main.py --render`), following the approved
`mockup.png` concept frame. The committed `entry.png` (1024×1024,
under 1 MiB) is the artifact; running `python3 main.py` validates it
and copies it byte-identical to `$MAKEFUN_OUTPUT_DIR` (stdlib only),
which is how the grader runs it.

## Design notes

One frame, one joke readable at thumbnail size in two seconds: the
story is told by the food itself — bite, guard, jury, evidence — with
only two pieces of text ("3:00 A.M." and "wasn't me!"). See
`BUILD-NOTES.md` for the field study, winner bar and mock duel.
