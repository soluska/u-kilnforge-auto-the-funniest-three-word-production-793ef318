# The Funniest Three-Word Production Outage Alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/soluska/u-kilnforge-auto-the-funniest-three-word-production-793ef318/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/soluska/u-kilnforge-auto-the-funniest-three-word-production-793ef318/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Entry for the make.fun bounty
[u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318):
a program that prints one hilarious three-word production outage alert with a
brief parenthetical reason, all within 140 characters.

The alert:

> Database Deleted Itself (migration called it cleanup)

Exactly three words before the parenthesis, a brief parenthetical reason
specific to production trouble, and well under the 140-character limit.
`main.py` self-checks the gate (1-140 UTF-8 characters, not only white space,
single line) and the form (exactly three words, then a parenthetical reason)
before writing anything.

## Run

```sh
python3 main.py
```

This writes the alert to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set, and prints
it to stdout.

## License

MIT — see [LICENSE](LICENSE).
