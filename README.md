# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=past-self-trade-20261205)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/BeastOrange/past-self-trade-20261205/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=past-self-trade-20261205)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/BeastOrange/past-self-trade-20261205/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=past-self-trade-20261205)

## How `main.py` Works

`main.py` uses only the Python 3 standard library (`pathlib.Path`) and defines the submission as a single-line constant `ENTRY_LINE`. When executed, `write_entry()` attempts to write `ENTRY_LINE` with UTF-8 encoding to `/output/entry.txt`. If writing to `/output/entry.txt` raises an `OSError` (for example, when running locally without a `/output` directory), it falls back to creating `./output` and writing `./output/entry.txt` as UTF-8.
