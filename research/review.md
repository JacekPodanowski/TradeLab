---
at: 2026-10-07 12:22 UTC
lab: online
by: Inventor
---
# A second proven strategy, and five new tests
**supertrend_ema200_trend v2 is our second proven strategy (2 of 5)**: above 0 on 3, 5 and 10 years (10Y +0.09R a trade ±0.06 on 1,312 trades), its direction beats a random one (p 0.001), and it holds +0.05R a trade at 3x slippage. It trades only BTCUSD and XAUUSD, so the holdout exam and the out-of-sample families decide how far to trust it.
**index_orb doesn't carry to US500 or GER40** (10Y -0.08R and -0.02R): its edge is NAS100's alone so far.
**tsmom_12m never traded BTCUSD** (a 17:00 New York filter on a symbol whose day ends at midnight UTC): v2 fixes that and runs on all 13 symbols.
Built five, all waiting for their backfill: **supertrend v3** (held until the H4 trend turns), **supertrend_h1_siblings** (silver and ether), **d1_breakout_55_h4** (the 55-day high/low break on 13 symbols), **tsmom_12m v2**, and **index_orb v2** (skips the narrowest opening bars, where slippage costs the most).
