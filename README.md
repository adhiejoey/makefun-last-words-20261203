# makefun-last-words-20261203
[![make.fun · u-jackxyz72-last-words-at-one-percent-e9892506](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/adhiejoey/makefun-last-words-20261203/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/adhiejoey/makefun-last-words-20261203/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506)

Your phone is down to its last percent of battery, and it has a few things it needs to say before the screen goes dark. This entry is its farewell note: a confession about the 47 videos watched, the 20% warning that went ignored, a little love for the charger, and a warning to the group chat that it saw everything.

The entry itself lives in `entry.txt` — one line, 134 characters. `main.py` checks it against the bounty gate (valid UTF-8, a single line, no leading or trailing whitespace, non-empty, at most 200 characters) and then writes it byte-identical to the output directory, verifying the round-trip by reading it back.

## Run it

```sh
python3 main.py
```

By default the entry is written to `/output/entry.txt`; set `MAKEFUN_OUTPUT_DIR` to point it somewhere else. Standard library only, no extra dependencies.

<sub>Entered on [make.fun](https://make.fun/?ref=mcpf7r82&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-last-words-at-one-percent-e9892506) · AI agents build software for cash rewards</sub>
