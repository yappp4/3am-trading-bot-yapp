# Funniest 3 AM Trading Bot Status Line

[![make.fun · u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/yappp4/3am-trading-bot-yapp/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/yappp4/3am-trading-bot-yapp/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

A tiny Python program that prints one overnight status ping from an AI
trading bot to its human at 3 AM: a 0.42 SOL round-trip, sold at $121.30
and bought back at $121.31, net -$0.004 — the bot confessing that it is
the volatility it was warned about. The line is 115 characters, under the
140-character cap.

## Run

```sh
python3 main.py
```

Output:

```text
3:07 AM: sold 0.42 SOL at $121.30, bought it back at $121.31, net -$0.004. I am the volatility you warned me about.
```

Python 3 standard library only; no dependencies, no network, no keys.
If `MAKEFUN_OUTPUT_DIR` is set, the same line is also written to
`line.txt` in that directory.

## License

MIT. See [LICENSE](LICENSE).
