# nerd-forum-strategies-scan
Searched: mql5.com (forum index, Trading Systems section, CodeBase library comments), prorealcode.com (ProOrder backtest section, strategy threads). Result: 5 items. Blocked or empty sites: forum.wilmott.com (JS bot challenge — use archive.org); prorealcode subforum URL with trailing `backtesting` slug 404s (correct slug is `proorder-support`).

## ⭐ 1 · STRATEGY · Nikkei EA That Only Buys When Volume Is Quiet — **USER MARKED THIS ONE AS IMPORTANT**
**Rules (as published):** JPN225 (Nikkei 225) M15, long-only. Buys only when all three hold: price leans up, momentum is not stretched, **and volume is quiet** (relative-volume gate — the inverse of the usual "buy on high volume" assumption). Flat by 17:00 (no overnight). Exact thresholds are in the source, not in the description.
**Source:** free, fully open code → https://www.mql5.com/en/code/78027 ; forum thread https://www.mql5.com/en/forum/517591 (posted 2026-10-04, author Tomasz Wojciech Forszpaniak).
**Evidence:** backtest 2022–2026: **PF 1.68, +18.5%/yr, 8.5% max drawdown, claims to pass 15 stress tests**; headline "87.8% 2021 to YTD". Costs: not stated in the description — must check whether the source charges commission/spread.
**Critique:** the quiet-volume gate is genuinely new here (nothing in failed.md/known.md tests volume as a *contrarian* intraday filter); caveats: single symbol, long-only = one-regime sample, "15 stress tests" is unverifiable marketing language until we see what they are, and JPN225 on our feed may be a CFD with different hours/spread than the author's.
**Survives costs?** plausible: M15 + flat by 17:00 + a gate that fires on *low* volume (i.e. calm conditions, smaller adverse moves) is the right shape; needs the spread check on JPN225/NAS100.
**Next step:** fetch `/en/code/78027`, extract the three thresholds exactly, re-test on our JPN225/NAS100 M15 with full costs; ablate the volume gate vs the momentum gate separately.

## 2 · STRATEGY · Stochastic Daily Breakout for Gold (XAUUSD H1)
**Rules:** both directions; when the stochastic signal line turns, place a stop order at yesterday's high/low, filtered by a Bollinger band. Self-contained, no custom indicators.
**Source:** https://www.mql5.com/en/code/77900 ; thread https://www.mql5.com/en/forum/517432.
**Evidence:** real-tick backtest XAUUSD H1, Jul 2021–Sep 2026: **+245% on $1,000 at fixed 0.01 lot, 23.9% max equity DD**.
**Critique:** the trigger (yesterday's high/low stop order) is the **failed ORB family** — flagged as near-duplicate; the stochastic-turn timing gate is the only new ingredient. Fixed 0.01 lot = no compounding, so +245% over 5y is modest; costs unstated.
**Survives costs?** doubtful in this form (ORB family already retired); worth one falsification run with the stochastic gate isolated.
**Next step:** treat as a *family test*, not a new strategy — reproduce the stochastic gate alone against random-day stops as a placebo.

## 3 · FORMATION · PRT Bands break with 2×ATR bracket (DJ 1h) — the cost-kill case study
**Rules:** full ProBuilder code in-thread: close crosses above PRTBANDSUP → long, below PRTBANDSDN → short, TP and SL both 2×ATR(14), no position cumulation, opposite-band cross exits.
**Source:** https://www.prorealcode.com/topic/prt-bands-strategy (and the /-2 follow-up).
**Evidence:** profitable in the author's backtest — **and the forum's own reply: "if you add the spread of 3.6 the strategy isn't profitable anymore"**; author confirms it survives only the last 12 months at DJ spread 3.6–9.8.
**Critique:** band-break + fixed ATR bracket on an index; no edge after spread. Included as evidence that this forum applies cost critique to itself — a good signal for the source's other threads.
**Survives costs?** no — the forum already showed it dies.
**Next step:** none; archive as a NOT-TO-TRADE with a documented cost kill.

## 4 · RESOURCE · "The best strategies of Prorealcode" — 208 library strategies backtested and ranked
**What:** one member backtested all 208 ProRealCode library strategies, ranked by performance, criteria = more than 2× capital after a 200,000-unit backtest **with walk-forward**, result in a Google Sheet; thread has 44 replies naming forum-only strategies never published in the library.
**Source:** https://www.prorealcode.com/topic/the-best-strategies-of-prorealcode-backtest-update/ (closed, 2022); sheet: https://docs.google.com/spreadsheets/d/18H_g4an06tuIS6_Qh1rGQ5rBrijSIycvSfmJaXNsBgs/edit#gid=1077785686
**Evidence:** sheet not yet fetched; the walk-forward criterion is stricter than anything else seen on this forum.
**Critique:** 2022 data, vendor-adjacent author (Meta Signals Pro), costs/spread model unknown per strategy.
**Survives costs?** unknown — it is a *ranking*, not a trade.
**Next step:** fetch the sheet (public export CSV: add `/export?format=csv`), keep only rows on our symbols/timeframes, then pull those `.itf`/source pages.

## 5 · RULES · Forum-honest negative results worth keeping (methodology, not trades)
- **"Scalping system shows zero directional edge across 31 features"** (https://www.mql5.com/en/forum/517101) — author tested 31 features on 60 trades, found no edge, asks for sanity check; commission was 40% of the loss. Model of how *we* should report a dead system.
- **"A ProOrder sizing trap: backtests perfectly, then fails live"** (https://www.prorealcode.com/topic/a-proorder-sizing-trap-backtests-perfectly-then-fails-live/) — position-sizing convention that passes backtest and breaks live; read before trusting any ProOrder number.
- **"Session-range EAs and the DST gap"** (https://www.mql5.com/en/forum/517402) — GMT+2/+3 servers vs US DST: session windows shift for one week in March/October. Read before writing any session-gate test (our session gates inherit this bug).
- **"Best practices for parameter optimization of gold trading EAs"** (https://www.mql5.com/en/forum/513663) — walk-forward beats single-period optimisation; gold-specific.

## Good places for future searches
- `https://www.mql5.com/en/code/` — CodeBase: free, fully open MQL5 EAs with backtest screenshots; filter for recent + XAUUSD/index symbols. The library comments feed (`/en/forum/art`) is where new ones get announced.
- `https://www.mql5.com/en/forum/trading_systems` — strategy-discussion section (4k topics), plain fetch.
- `https://www.prorealcode.com/forum/prorealtime-english-forum/proorder-support/` — 4.5k backtest threads, plain fetch (note: slug is `proorder-support`, not the pretty name).
- `https://www.prorealcode.com/library/` — 1,700+ ProBuilder scripts with descriptions; use the ranking sheet (item 4) to shortlist instead of browsing.
