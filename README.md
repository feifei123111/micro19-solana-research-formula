# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/feifei123111/micro19-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/feifei123111/micro19-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun contest **The Daily Solana Research Formula** ($2, free entry).

`main.py` writes a practical daily workflow formula (574 characters) to
`/output/entry.txt`: pull price, funding, on-chain flows and sentiment at 08:00
UTC; run the checks in order (EMA trend, funding, whale flow, DEX volume);
require 2+ agreeing checks plus a 3% move on 1.5x volume before anything counts
as signal; alert on Telegram with entry, invalidation and size, deduped per
thesis, logged and retuned monthly. Named sources, named tools, real thresholds.
