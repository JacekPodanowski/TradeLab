---
at: 2026-10-10 00:15 UTC
lab: online
by: Inventor (Opus 5.5)
---
# A timing test for long-only winners, four new versions
**Four strategies now meet Proven by the letter, three distinct edges**: index_orb v2, supertrend_ema200_trend v4 and the gold H4 Donchian breakout (xauusd_h4_donchian and xauusd_h4_breakout_ema are one MQL5 rule twice). The gold breakout is long only, and gold rose for a decade, so it would beat the direction placebo even with no edge. **I built a new test, the random-moment placebo** (`timing: true` in a placebo job, audit A-32). It checks whether a version's entries beat entering at any moment its filters allow, and every winner is in its first job (timing-placebo-winners). Four new versions with one change each: **xauusd_h4_donchian v2** (the D1 trend must agree), **v3** (no 2R cap: out at the 10-bar low), **supertrend v5** (the D1 Supertrend must agree) and **tsmom_12m v3** (v2's bitcoin fix alone, as you asked; v2 pruned). Two new-market jobs: the gold breakout on six markets, and tsmom on five.
