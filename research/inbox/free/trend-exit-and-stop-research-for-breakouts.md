# trend-exit-and-stop-research-for-breakouts
Searched: web search (trailing/chandelier/turtle exit studies), GitHub API (chandelier + trend-exit repos), Substack/Beehiiv/broker blogs. Result: 5 items. Blocked or empty sites: stratbase.ai timed out once (its multiplier table came from the search cache); SetupAlpha's top-4 exits are paywalled (only the worst 4 are public); GitHub search returned almost no real exit-comparison repos (Pine clones).

## 1 · STRATEGY · EMA trend with a Chandelier (highest-high ATR) exit — BTCUSD, XAUUSD H4
**Rules:** trend entry: EMA(fast) crosses EMA(slow) (source: EMA 50/200). Exit: close below the Chandelier line = highest high of the lookback minus mult × ATR (source: 22-period high − 3.0 × ATR(22)); mirror for shorts. The source runs no fixed target and no separate stop; here the Chandelier line is the exit and a wide 4×ATR stop is a disaster stop only.
**Source:** StratBase.ai, "ATR Trailing Stop Guide: Chandelier Exit & Volatility"; rules restated in Arrow Algo, "Chandelier Exit Strategy: Algo Trading Guide" (Donchian-20 + 3-ATR Chandelier + 200-EMA regime). https://stratbase.ai/en/blog/average-true-range-trailing-stop · https://arrowalgo.com/chandelier-exit-strategy/
**Evidence:** BTC/USDT daily, 2020–2024, 50/200 EMA cross entry, same entries every row: Chandelier 22/2.0 PF 1.44 (42 tr), 22/2.5 1.56 (38), 22/3.0 **1.61** (34, max DD 22%), 22/4.0 1.54 (28, DD 28%); fixed 10% trail 1.28 (38); fixed 5% trail 1.09 (56). No trade-by-trade data, no cost value, no OOS. A second page (Volatility Box) on 200 S&P swing setups: Chandelier(22/3) expectancy +$0.81/trade vs ATR-2.0 +$0.72 vs fixed +$0.41.
**Critique:** BTC 2020–2024 is a bull market that flatters any long trend-following exit; 34 trades at 3.0 is a small sample; costs and OOS are unstated; it is a daily test (we proxy it on H4). Revisits our failed trailing lines `donchian_trend`, `supertrend_h4_diversified`, `d1_breakout_55_h4` — all lost with a plain ATR trail; the only change here is that the exit anchors to the highest high and only ratchets up.
**Survives costs?** Plausible: BTCUSD round trip ≈ 40 and XAUUSD ≈ 0.42, small against a 2–4 ATR H4 stop; but the source never charged costs, so unproven.
**Next step:** test 10y H4 BTCUSD + XAUUSD, chandelier exit vs our archived plain-ATR trail and vs fixed-target/break-even on the same entries; sweep len 14–30 and mult 2–4 for a plateau.
**File:** strategies/chandelier_exit_trend/v1.tsf.yaml

## 2 · STRATEGY · Donchian(20) breakout + fixed 2-ATR stop / 6-ATR target — XAUUSD, XAGUSD H4
**Rules:** enter long on a close beyond the previous 20-bar channel high (short mirror); place a fixed bracket at the fill: stop 2 × ATR, target 6 × ATR; no trailing, no break-even. Both the source's default bracket and the wider 8×ATR target (which won the silver/gold 4H cells) are left as tunable choices.
**Source:** PrimeFold Press, "The Exit Rule That Survived" and "The Turtle System Is Famous for the Wrong Reason". https://primefoldtools.beehiiv.com/p/the-exit-rule-that-survived · https://primefoldtools.beehiiv.com/p/the-turtle-system-is-famous-for-the-wrong-reason
**Evidence:** 12 audit-validated (strategy × symbol × timeframe) cells, 4 exit variants each: the fixed 2-ATR/6-ATR bracket won 7/12 outright; a trailing stop + break-even won **0/12** and hurt PF on 9/12. On an XAGUSD 4-hour turtle breakout the trailing stop cut PF **2.07 → 0.88** while a wide 8-ATR target gave 2.52; on copper every exit stayed 1.39–1.52 (no exit rescued it). Wide target won the silver and gold 4H cells.
**Critique:** newsletter with AI imagery; no code, no period, no trade counts, no cost model, "validated cells" undisclosed — the exact rules are the only solid part. Revisits `donchian20_breakout_continuation` and `donchian_trend`; new here is that the exit is the variable and break-even/trail is the loser.
**Survives costs?** XAGUSD round trip ≈ 0.056, XAUUSD ≈ 0.42; small against a 2-ATR H4 stop, and a fixed bracket pays no re-entry spread that a trail/break-even would.
**Next step:** A/B fixed bracket vs trailing vs break-even on 10y H4 XAUUSD/XAGUSD with the same 20-bar entry; then vs 55-bar.
**File:** strategies/turtle_fixed_bracket/v1.tsf.yaml

## 3 · RULE · On one fixed trend entry, a plain time exit beat both channel exits
**Rules/finding:** fixed entry = buy a Russell-1000 stock on a close back above its 200-day average, fill next open; 56 exit variants raced on the same 105,708 trades over 26 years, each keeping a close-below-200-day backstop. Worst→best: give-back-of-profit exit **−0.02%/trade** (tight setting −0.14%, clustered t −3.6); close-only channel (lowest close, 20d) +0.17%, and its 5-day setting is the worst cell (−0.17%, ends two thirds of trades); Donchian low channel (lowest low, 20d) +0.24% and beats the close version at every lookback; **time exit** (fixed holding limit, 126-bar/6-month variant in the code) +0.52%, and the 12-month setting +1.03%. Shorter lookback = more exits = less money; using intraday lows beats using closes by ~0.1%/trade at every setting.
**Source:** SetupAlpha, "I Tested 56 Trailing Stops on 105,708 Trades. The One That Wins Most Often Makes the Least Money." https://setup4alpha.substack.com/p/trailing-stop-vs-fixed-stop-tested
**Evidence:** 105,708 trades, 26 years, "after commission and slippage" (amount unknown); only the worst 4 of 8 exits are public (top 4 paywalled).
**Critique:** US equities, daily, long-only in a mostly rising window — not our symbols; the 200-day backstop means every "exit" is an add-on to an existing exit; costs and the top-4 ranking are hidden.
**Survives costs?** Not directly; the transferable rule — a time stop can beat a channel exit, and a Donchian-low channel beats a close-anchored one — is cheap to test on our H1–H4 breakout entries.
**Next step:** on the same Donchian/EMA H1–H4 entries, compare a channel exit vs a time exit (`time_exit_bars`) vs a plain trail in R per trade after costs.

## 4 · RULE · Trailing + break-even is the worst exit on validated breakout cells; break-even misreads a normal pullback
**Rules/finding:** same breakout entries, four exits only: fixed bracket (2-ATR stop / 6-ATR target), trail + break-even (stop to entry at +1R, trail 1R behind the close at +2R), tight target (4-ATR), wide target (8-ATR). The trail+break-even variant won **0 of 12** cells; the fixed bracket won 7, the wide target 3 (silver/gold 4H), the tight target 2. The author's read: trend cells "move toward target, revisit entry, then complete the move", so moving to break-even exits on the normal pullback before the move pays. Consistent with Kaminski & Lo: stop-loss rules add value only where returns have momentum; a break-even stop is a stop with a tighter threshold.
**Source:** PrimeFold Press (same posts as item 2); Kaminski & Lo, "When Do Stop-Loss Rules Stop Losses?", Journal of Financial Markets 18 (2014) 234–254. https://chesler.us/resources/academia/stop%20losses.pdf
**Evidence:** 12 cells, 48 backtests per run, PF only; no costs/period. Kaminski & Lo: under a random walk a stop always lowers expected return; with momentum the "stopping premium" turns positive (SPY futures, 150/75-day rolling autocorrelation flips between momentum and mean reversion).
**Critique:** the 12 cells and their periods are undisclosed; only PF is reported; the break-even/trail loss is a single newsletter's result.
**Survives costs?** Directionally yes: a break-even move plus a trail churns in and out and pays our spread/slippage on each re-entry, so it should be tested before it is adopted — never inherited as "discipline".
**Next step:** A/B our breakout entries with and without a break-even + trailing overlay, on our symbols and costs, and keep the setting only on a plateau.

## 5 · LEAD · Daily gold Turtle System 2 (55/20 channel exit + 2N stop): real R but tail-dependent
**Rules:** System 2 — buy stop 1 tick above the 55-day high (short mirror), exit at the opposite 20-day extreme, protective stop 2N (N = 20-day ATR); optional pyramiding one unit per N/2 up to four. System 1 — 20-day entry, 10-day exit, skip after a winning breakout. Fills at the level on 1-minute bars, or at the open on a gap.
**Source:** ripbacktest.com, "Turtle Trading Backtest: Daily Gold, 2004 to 2026". https://ripbacktest.com/posts/turtle-trading-gold-daily/
**Evidence:** XAUUSD daily, 2004–2026, $0.30/oz round-trip cost, a self-test against an independent reimplementation, and a time-shifted placebo (500 runs). After costs: S2-1U **103 trades, +0.62R/trade, PF 2.18**; S2-4U 117 trades +1.92R PF 2.29; S1-1U 189 +0.18R PF 1.44; S1-4U 189 +0.42R PF 1.35. Placebo: S2 at the 98.6/97.2 percentile (clears the 95 bar), S1 at 94.0/82.8 (fails). BUT removing the 10 best trades leaves every variant below zero; development t-stats 0.76/0.19/1.42/1.20 (need 2.0); S2 trades only ~4–5 times a year, and the long side carried all the profit.
**Critique:** daily bars and multi-week holds; the source itself calls it "buried"; only ~103 trades in 22 years so a handful of trades decides the result; $0.30/oz is below our gold 0.42 round trip and ignores swap (gold pays three nights per week).
**Survives costs?** Marginal: swap on weeks-long gold holds plus the 0.42 round trip eats into +0.62R, and the edge is tail-driven — but the channel exit + 2N stop is the honest Turtle comparison and beats System 1 at the same cost.
**Next step:** the engine trades M1–H4 only (D1 is context), so a daily-bar Turtle cannot be coded as written — no file. Test the 55-high entry / 20-low exit / 2N stop on H4 as a proxy, or tell the Lab to add D1 entries if this is wanted.

## Good places for future searches
- https://ripbacktest.com/ — gold/futures daily backtests with self-tests, a placebo control and stated costs; the best-evidenced source this pass.
- https://primefoldtools.beehiiv.com/ — exit-variant matrices over "validated cells" (weak sourcing, exact testable claims); two posts on exits/entries.
- https://setup4alpha.substack.com/ — isolated-exit tests (56 rules, 105,708 trades, RealTest code); the top exit tiers are paywalled.
- https://stratbase.ai/en/blog/average-true-range-trailing-stop — ATR-trail vs fixed-% comparisons with per-multiplier tables (no costs/OOS).
- https://bethepuck.com/guides/turtle-system-1/ · https://github.com/trustdan/trend-following-backtesting-strategies — Turtle rules and exit variants, plus an "exit-bug" post-mortem worth reusing.
- https://chesler.us/resources/academia/stop%20losses.pdf — Kaminski & Lo: when a stop/trail adds value (momentum) and when it subtracts (random walk).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `chandelier_exit_trend` (strategy): Imported: `strategies/chandelier_exit_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `turtle_fixed_bracket` (strategy): Imported: `strategies/turtle_fixed_bracket/v1.tsf.yaml`, untested; the Lab tests it by itself
