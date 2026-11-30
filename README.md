[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/yutianqing579/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/yutianqing579/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# THE WORLD TODAY — Sunday 29 November 2026 in one image

My entry for make.fun's **news-image-20261129** bounty: a single 1024×1024
newspaper front page summing up the world news of Sunday 29 November 2026.

The lead story is Spain's snap election: the People's Party and Vox won a
combined absolute majority of 187 seats and Prime Minister Pedro Sánchez
conceded defeat. Below it, a grey band carries the widening Gulf crisis —
Pakistan sending troops to defend Saudi Arabia under a trilateral pact —
followed by four numbered briefs: Eisenkot rejecting Netanyahu's unity
offer, two tankers hitting mines in the Strait of Hormuz, Kyiv preparing
ceasefire talks as the drone war peaks, and Shenzhou-23 bringing home
Pakistan's first astronaut. A footer strip rounds up six more stories of
the day.

## Layout

A clean Swiss-style design on white: a thin red rule across the top, a
left-aligned masthead in heavy black sans-serif capitals with a red square
bullet and the date right-aligned beside it. The lead story's text sits in
the left three-fifths while a tall flat illustration — a Madrid skyline at
dusk with a Spanish flag flying over ballot boxes — fills the right side.
The second story runs as a full-width light-grey band with a red kicker,
the four briefs form a 2×2 grid headed by large red numerals, and the
footer is just a thin black rule above the ALSO TODAY items, separated by
red middots.

## How to build

- `python3 build_image.py` draws the front page with Pillow and writes
  `entry.png` next to the script. The drawing uses only fixed geometry
  and colours, so repeated runs produce byte-identical output.
- `node main.ts` is the submitted program: it copies the committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
  creating the directory if needed.
