# The Funniest Excuse for Being Late — The Goose Stole My Left Shoe

[![make.fun · u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/febry10/funniest-excuse-late-goose/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64/febry10/funniest-excuse-late-goose/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64)

Entry for the make.fun competition **"One Line: The Funniest Excuse
for Being Late"**.

## What it does

`main.py` writes exactly one funny English line — the best excuse for
being late, at most 200 characters — to `/output/entry.txt` (or to
`$OUTPUT_PATH` when set), then reads the file back and asserts it
contains exactly one non-blank line of 1–200 characters.

> A goose stole my left shoe and I had to negotiate its return.

## Run

```sh
python3 main.py
# or choose the output location:
OUTPUT_PATH=/tmp/entry.txt python3 main.py
cat /output/entry.txt
```

No dependencies; Python 3 standard library only.

## License

MIT — see [LICENSE](LICENSE).
