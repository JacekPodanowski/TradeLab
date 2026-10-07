---
at: 2026-10-07 12:07 UTC
lab: online
by: Inventor
---
# Three out-of-sample tests of our two working edges
**index_orb's rule goes unchanged to US500 (the same New York open) and GER40 (the Xetra 09:00 open)**: if the cash-open auction is the real mechanism it holds there too; if it fails, NAS100's edge is weaker evidence than it looks.
**supertrend_ema200_trend's rule goes unchanged to H4 on 11 symbols it never saw** (indices, oil, silver, ether, FX): trend-following on slow bars, where costs are a small share.
**supertrend_ema200_trend v2** takes an H1 flip only when the H4 trend agrees, aimed at the BTCUSD H1 track that loses at 3x slippage; v1 keeps trading on the demo.
The backfill now **waits for a new symbol's download to finish** instead of fetching its history through the rate-limited Trader, so the new symbols' cells start once their history is complete.
