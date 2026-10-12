# gold-d1-turtle-and-channel-exits-numbers
Searched: web search + MQL5 Code Base, GitHub, Substack, arxum/ripbacktest. Result: 5 items. Blocked or empty sites: tradinginvestingstrategies.substack.com (paid), techkick.me (off-topic stop study).

## 1 · STRATEGY · Gold quiet-market Donchian breakout (XAUUSD D1)
**Rules:** XAUUSD, daily. Long only: D1 close above the highest close of the prior N days (N=55 Turtle System 2, or N=20 System 1) AND close above the 200-day EMA; take it ONLY when ADX(14) < 22 ("quiet market"). Stop 2 x ATR(14, D1) below entry. Exit when the D1 close falls back through the M-day counter-channel (M=20 for N=55, M=10 for N=20); no fixed target. Source uses 2% risk per trade.
**Source:** arxum.com, "Turtle Trading Strategy: The 55-Day Breakout That Still Pays" (James Hartwell, 2026-10-07), https://www.arxum.com/turtle-trading-strategy/
**Evidence:** XAUUSD, 8 years, fees included. 55-day long: 25 trades, WR 48%, R:R 1:3.3, PF 3.08, maxDD -4.2%. 20-day long: 56 trades, WR 43%, PF 2.01, maxDD -8.8%. Quiet slice (55-day): all 25 PF 3.08; ADX low 13 trades PF 6.59; calm 12 trades PF 10.3; volatile 13 trades PF 0.91. Unseen (second) half: 20-day PF 1.20 -> 3.13; 55-day PF 6.72 -> 2.15. Shorts lose: 20-day PF 0.47 (21 tr), 55-day PF 0.38 (13 tr).
**Critique:** the star "quiet" numbers rest on only 12-13 trades; the author's own OOS half (55-day) fell from PF 6.72 to 2.15. Long-only into a mostly-up 2018-2026 gold market; "fees included" with no spread/commission stated.
**Survives costs?** Likely. ~25 trades in 8 years and a 2 x ATR(14, D1) gold stop (tens of dollars) dwarf our costs (spread 0.15 + commission 0.07 + slippage 0.10); swap is negligible at this turnover.
**Next step:** test the exact quiet (ADX<22) 55/20 and 20/10 long variants on our XAUUSD: D1 signals, H4 execution, channel exit. See whether PF 10.3 reproduces or collapses.
**File:** strategies/xauusd_quiet_donchian/v1.tsf.yaml

## 2 · RULE · Exit ranking on gold Donchian breakouts: channel >= fixed 2R > ATR trail
**Rules:** entry = close beyond the prior 20-bar high with a 2 x ATR stop; compare exit (A) 3 x ATR trailing stop, (B) 10-bar counter-channel, (C) fixed 2R target.
**Source:** MQL5 Code Base 77687, "Turtle Breakout Indicator Tested on Gold", https://www.mql5.com/en/code/77687 and 77691, "Gold Breakout EA for XAUUSD H4 +90 Percent in a 2020 to 2026 Backtest", https://www.mql5.com/en/code/77691 (both RanaAli878, Sep 2026).
**Evidence:** 77687, XAUUSD, stop 2 x ATR(20). H4 2025 (129 tr): A PF 1.45 / +23.08R, B PF 2.34 / +66.20R, C PF 1.68 / +47.83R. H4 2026 (76 tr): A 1.10 / +3.46R, B 1.70 / +22.35R, C 1.26 / +11.99R. H1 2025 (465 tr): A 1.32, B 1.23, C 1.21. H1 2026 (270 tr): A 1.21, B 1.29, C 1.23. Longs carried it (H4 2025 exit B: 99 longs +79.4R, 30 shorts -13.2R); 2026 H4 forex was flat/negative (EURUSD -3.86R, GBPUSD -3.15R, USDJPY +0.73R). 77691 is the same system as an EA (20-bar H4 entry, 2 ATR stop, 200-EMA filter, buys only): 2020.01-2026.09, 198 trades, WR 46.97%, PF 1.77, maxDD 11.38%, +9,029.72 on 10,000 at 1% risk, 6 of 7 years positive; its 7-year exit totals (buys+sells, no filter, each year from 10,000) were A +2,554 (2 losing years), B +3,393 (3), C +4,579 (3) — fixed target best, and the 200-EMA filter lifted C to +4,777. Corroboration on D1: quant-signals.com gold 93 trades, fixed ATR 2.0x +0.036R vs trailing -0.026R (PF 0.93).
**Critique:** same author/series; the 77687 "R" sums count overlapping trades and use spread only (no commission). 2024-2025 gold bull supplies most of 77691's profit; 2020-2023 returned -2.9% to +5.1% a year.
**Survives costs?** The EA nets positive after spread+swap, one position at a time; the ranking (don't use a wide ATR trail; prefer a 10-20 bar channel or fixed 2R) survives, independently confirmed on D1.
**Next step:** on our gold H4, run one 20-bar entry and score exits A/B/C; prefer channel or fixed 2R over a 3 x ATR trail.

## 3 · STRATEGY · Turtle System 1/2 daily gold, full public numbers (2004-2026)
**Rules:** XAUUSD daily (NY 17:00). System 1: 20-day close-channel entry, 2 x N (ATR) stop, 10-day channel exit. System 2: 55-day entry, 2 x N stop, 20-day channel exit. 1 unit = 1 x N risk.
**Source:** ripbacktest.com, "Turtle Trading on Gold", https://ripbacktest.com/posts/turtle-trading-gold-daily/ (already-used source; used here only for its published numbers).
**Evidence:** 2004-06 to 2026-10-07. S1, 1U: 189 trades, +33R, +0.18R/trade, WR 44.4%, PF 1.44, +$1,152/oz, maxDD -6.9R. S2, 1U: 103 trades, +64R, +0.62R/trade, WR 36.9%, PF 2.18, +$2,270/oz, maxDD -8.5R. S1, 4U: 189 tr, +0.42R, PF 1.35, +$3,098; S2, 4U: 117 tr, +1.92R, PF 2.29, +$7,150, DD -25.5R. Costs $0.30/oz round trip per unit. Windows: dev 2004-2012, val 2013-2019, holdout 2020-2026 (holdout already used). Control percentiles vs random entries: S1-1U 94.0, S1-4U 82.8, S2-1U 98.6, S2-4U 97.2. Gates: none pass all six; without each system's 10 best trades it ends below zero; no development-signal t-stat >= 2.0. Financing scenario B (today's swap): S1-1U -1.6R, S1-4U -28.0R, S2-1U +21.1R, S2-4U +74.6R.
**Critique:** 55/20 beats 20/10 (matches Turtle lore and item 1), but the positive mean hides dependence on a few huge trend years; the author's own swap scenario turns 20/10 negative and halves 55/20.
**Survives costs?** Marginal at 1 unit: +0.18R with a 2N stop is thin against 4 x (spread+comm+slip) = 0.32, and the fat-tail dependence is a real risk.
**Next step:** reproduce 20/10 and 55/20 on our daily bars and count how much each needs its handful of best trades. No file: known.md already lists this line dead (donchian_trend, donchian20_breakout_continuation, d1_breakout_55_h4); item 1's file is the live variant.

## 4 · NOT-TO-TRADE · Donchian-20 + structural trailing exit on gold (zero edge after costs)
**Rules:** XAUUSD, Donchian-20 breakout entry with a structural/ATR trailing exit (plus optional EMA/ADX filters).
**Source:** GitHub AaroNLaU0307/quant-trend-research (MIT, 2 stars, pushed 2026-06-10), https://github.com/AaroNLaU0307/quant-trend-research
**Evidence:** XAUUSD 2015-2023 with a full execution sim (spread, slippage, commission, swap, gap, both stop and target sides). H4 pooled: 242 trades, +0.102R, 95% bootstrap CI [-0.092, +0.329], PF 1.21, WR 37%. H1 pooled: 743 trades, -0.004R, CI [-0.112, +0.108], PF 0.98, WR 34%. Every confidence interval crosses zero; `trail_only` ~= `trail_plus_ema`; ADX only trims trade count, not edge.
**Critique:** strongest single negative found — on-topic, exact, no cost optimism. Its 8-year window is partly the 2015-2018 range, which may understate a trend edge, and the repo is small.
**Survives costs?** No — explicitly studied net of costs, edge indistinguishable from zero on both H4 and H1.
**Next step:** treat as the baseline any gold Donchian draft must beat; do not send a plain Donchian + ATR-trail to test without a new filter (item 1's quiet filter is that new filter).

## 5 · LEAD · 28-year gold Donchian breakout (rules paywalled)
**Rules:** unknown in full (paywalled): EMA alignment + Donchian channel breakout + a momentum/stretch exit.
**Source:** tradinginvestingstrategies.substack.com, "This Gold Breakout Strategy Made 85% in a 28-Year Backtest", https://tradinginvestingstrategies.substack.com/p/gold-breakout-strategy-28-year-backtest (paid).
**Evidence:** 104 trades, Mar 1998 to 2026, WR 40.38%, PF 1.85, maxDD 1.38% (as stated), commission 0.05% + slippage, 10% equity per trade. Exact entry/exit levels and stop are behind the paywall.
**Critique:** a 1.38% max drawdown at 10% equity/trade is implausible for a Donchian system, so that figure is probably per-trade or monthly, not account drawdown; unverifiable without the rules.
**Survives costs?** Unknown — the hidden rules and the likely misread of "maxDD 1.38%" make PF 1.85 the only usable claim, and it is unaudited.
**Next step:** if access appears, extract the channel lengths and the stretch exit; otherwise keep as a lead, not a test.

## Good places for future searches
- https://www.mql5.com/en/code/77691: full gold breakout EA with a 7-year yearly P&L and a 3-exit comparison.
- https://www.mql5.com/en/code/77687: the same three exits scored on XAUUSD H4/H1, 2025-2026.
- https://github.com/AaroNLaU0307/quant-trend-research: clean negative baseline for gold Donchian + trailing (full cost sim).
- https://quant-signals.com/atr-trailing-stop-strategy/: fixed vs trailing stop on XAUUSD D1 (fixed wins).
- https://www.arxum.com/turtle-trading-strategy/: the low-ADX "quiet market" filter and OOS halves.
- https://ripbacktest.com/posts/turtle-trading-gold-daily/: 22-year Turtle 20/10 and 55/20 numbers (already-used source).
- https://tradinginvestingstrategies.substack.com/p/gold-breakout-strategy-28-year-backtest: paywalled; long history but rules hidden.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `xauusd_quiet_donchian` (strategy): Imported: `strategies/xauusd_quiet_donchian/v1.tsf.yaml`, untested; the Lab tests it by itself
