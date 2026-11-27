# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Sid4436/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Sid4436/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

The world's news of Friday 27 November 2026 in one 1024×1024 poster: six stories that happened or were first reported that day, each with a drawn visual, a headline and a one-line summary.

| Panel | Story | Dated 27 Nov 2026 by |
|---|---|---|
| New Zealand | Final count of the 7 Nov election: coalition 65 of 130 seats, one short; Opportunity (7) holds the balance | Reuters, AP |
| China | State Council under Li Qiang calls on the "national team" to steady stocks; CSI 300 up over 4%, best day in two years | Reuters/Xinhua, Dow Jones |
| Turkey · Pakistan · Saudi Arabia | Erdogan completes Turkey's ratification of the Mecca joint defence pact (Official Gazette); Islamabad hosts talks under it | Reuters, AP |
| Ukraine | Russia launches 155 drones overnight into 27 Nov; 110 downed, hits at 27 locations; Estonia scrambles NATO jets | Ukrainian Air Force via Ukrinform, Kyiv Post |
| United Kingdom | DWP takes Universal Credit, PIP and pension online services offline after a cyber incident; NCSC investigating | GOV.UK (published 27 Nov), The Times |
| European Union | After 12+ hours of talks, Costa tells reporters early Friday there is no deal on the 2028–34 budget; 24 of 27 back a €45bn Ukraine loan | AP |

Stories dated 26 Nov or earlier (Sanofi–Insmed, Guinea-Bissau's election delay, the Hormuz mine claims) were left out.

`render.py` draws the poster with Pillow (fixed fonts and coordinates, no randomness) and writes `entry.png`; `main.ts` checks the file and copies it to `/output/entry.png`, with no network.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=bzy4wq1r&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
