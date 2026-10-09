# volatility-regime-gate-for-breakouts
Searched: web (StatOasis, Fractiz + independent rerun, QuantMonitor, arrowalgo, pyquantlab, StratForge, CoinQuant, pinescriptforge, MQL5 articles, GitHub API). Result: 5 items. Blocked or empty: papers.ssrn.com (abstract only — known blocked); GitHub search for vol-gated breakouts returned only 0–4-star clones (unverified).

## 1 · STRATEGY · Volatility-gated Donchian breakout ("Pattern Rotation")
**Rules:** on each bar close, break of the prior 20-bar Donchian channel (close above upper → long, below lower → short) is traded ONLY while the regime filter passes: ATR(14) >= ATR(50) (expanding-volatility regime; ratio threshold default 1.0). Below-baseline ATR → stay flat. One position at a time; source exit is a fixed 2:1 point bracket (NQ TP 200 / SL 100; GC 20/10), re-based here to ATR units (sl 1.0, tp 2.0). H1.
**Source:** Fractiz, "Pattern Rotation" (https://www.fractiz.com/strategies/pattern-rotation/) and independent rerun by Anup Shinde ("Backtesting Pattern Rotation across four setups", https://www.anupshinde.com/pattern-rotation-backtested/; its unfiltered baseline: https://www.anupshinde.com/breakout-continuation-backtested/).
**Evidence:** like-for-like (same engine, same 2020–2024 window, rules differ only by the gate) — NQ 1H: unfiltered $99,720, PF 1.08, Sharpe 0.50, MaxDD 42.1% → gated $178,151, PF 1.16, Sharpe 0.95, Sortino 1.68, MaxDD 24.79% (recovered in 369 d), 883 trades. GC 1H: unfiltered -$21,453, PF 0.97, MaxDD 58.1% → gated +$13,726, PF 1.02, MaxDD 52.7%. ES 1H gated $29,222, PF 1.05. NQ Daily gated PF 1.10, Sharpe 0.17 (78 trades). Costs not modelled ("unknown"); no OOS split; same author/platform ran both sides.
**Critique:** PF 1.05–1.16 is thin; GC at PF 1.02 is a coin flip before costs. The gate doubled NQ net and halved its DD, but the source admits the effect is NQ-1H-specific ("regime filtering does not give you an edge; it stops the market from taking yours away"). Daily timeframes add little (regimes shift too slowly).
**Survives costs?** On NAS100/US500 yes on bracket economics (cost ~1.5 pts vs a ~100-pt stop) but the edge is slim; on gold/XAUUSD no (PF 1.02 cannot carry our spread+slippage). Revisits failed donchian_trend / donchian20_breakout_continuation with the gate as new evidence, plus a with/without comparison.
**Next step:** run the draft on NAS100 & US500 H1; compare gated (regime_min 1.0) vs ungated (regime_min 0) on our book, both after our costs.
**File:** strategies/vol_gated_donchian/v1.tsf.yaml

## 2 · RULE · A gate is a trade-off, not an upgrade: mirror-tested volatility filters (15,552 backtests)
**Rules:** three exact gate definitions, all unit-free, all applied at entry only: (a) ATR% = ATR(14)/close below its own 100-bar median; (b) 20-day realized vol below median; (c) Bollinger width rising/above median. Judge any gate three ways: mirror test (does its opposite also "work"?), coverage floor (keep >=15% of signals), matched-pair scoring (compare the filter vs its control only within identical base settings).
**Source:** Ali Casey, StatOasis, "Do Volume and Volatility Filters Actually Improve RSI(2)? 15,552 Backtests Say Mostly No" (https://statoasis.com/post/volatility-filters-that-work-boost-strategy-performance-of-rsi2).
**Evidence:** SPY 1993–2026 (33.4 y) + ES futures 2007–2026, 80 filters x 48 base configs x 2 sides; each filter scored on 96 matched pairings. ATR%<100-d median: keeps 50.8% of signals, PF 2.31 vs 1.79 (+0.52), improves PF in 75.0% of pairings, DD -5.6 pts, but annual return -1.60 pts. Mirror: ATR(20) rising helps 70.8% of pairings, ATR falling 1.2%, and the other way around for ATR%>median (hurts 26.0%). Every one of 16 filters cut annual return (median -1.56 pts); net profit rose in 10 of 5,029 pairings (0.2%); return/drawdown improved in 12.5%. Filters keeping <15% of signals posted the biggest PF gain and repeated worst (25.6% reach 50 trades). Frictionless (no costs); authors note costs would narrow the gap in the filter's favour.
**Critique:** one base strategy (RSI(2), a family we already killed), daily bars, no walk-forward, no costs — the gap is conservative for the filters only because they trade less.
**Survives costs?** Yes as a testing discipline on our book; apply the mirror + coverage + matched-pair yardstick to item 1's gate before trusting any PF change.
**Next step:** for every gate we test on our M1–H4 book, also test its mirror (e.g. regime_min 1.0 vs 0.5) and require the mirrored side to not "work".
**File:** (no draft — a filter yardstick, not a tradeable rule)

## 3 · NOT-TO-TRADE · ATR-scaled breakout on EURUSD 4H: 27/27 configs lose after costs
**Rules:** entry long when close exceeds the prior N-bar high by > mult x ATR(14); short the mirror; exit after a fixed 3/5/8 bars; N in {10,20,30}, mult in {1.5,2.0,2.5}; one position, signals ignored while in a trade. This is the "decisive breakout" idea — the same impulse the expansion gate runs on, without a regime label.
**Source:** "ATR Breakout Backtest: 27 Configurations Tested on EUR/USD 4H", StratForge (https://strat-forge.com/blog/atr-breakout-backtest-results).
**Evidence:** 13.3 y, 22,193 bars (Jan 2013–Apr 2026), six non-overlapping WF windows (2 y in-sample, 1 y out-of-sample), 2.0-pip round-trip costs, both directions simulated: zero survivors; 23/27 negative expectancy after costs; 5- and 8-bar exits lost ~2x per trade vs 3-bar; rare signals (0.1–0.9% of bars). "First long-and-short study in the series — both directions lose."
**Critique:** our EURUSD round trip (~1.1 pips) is cheaper than their 2.0 pips, so a couple of configs near breakeven might flip on our book — but the whole-family verdict is the point: requiring extra ATR margin past the range does not create an edge on FX 4H.
**Survives costs?** Marginally less punishing at our cost level, still not promising. Skip unless traded against item 1's gate on NAS100.
**Next step:** none on EURUSD; if TradeLab wants the family tested, do it on H4 with our cost model and the 3-bar exit.
**File:** (none)

## 4 · LEAD / RULE · How to test a gate honestly: block-permutation placebo (the A/B comparison lies)
**Rules:** two-pass test on any EA: pass 1 records an accept/reject label per entry without enforcing it and reconstructs realized net PnL per trade; pass 2 enforces the filter and compares six tester metrics. Selection ability = accepted-minus-rejected mean PnL beaten by fixed-count placebo masks: individual shuffle, equal-block shuffles, circular shifts, plus a block-size sensitivity grid; only dependent-data tests that are significant at every block size establish an edge.
**Source:** Roberto Danilo Riccio, "Does This Entry Filter Really Add Edge? A Block-Permutation Test in MQL5", FilterEdgeAnalyzer.mqh (https://www.mql5.com/en/articles/23665).
**Evidence:** case study USDJPY M15, Jan 2020–Apr 2026, ~396 trades: entry = completed M15 bar above upper Bollinger(190, 2.0), exit below the middle band, filter = close above the D1 SMA(140). Enforcing the filter raised PF 1.63→1.82, payoff 1.08→1.31, Sharpe 2.28→2.87, cut MaxDD $94.10→$64.72 — but net dropped $429.33→$366.04 (396→280 trades) and the accepted-minus-rejected delta ($0.681/trade) is NOT unusual: block p 0.239, circular p 0.142, individual p 0.194, stable across block sizes 5–60. Verdict: operational improvement, selection NOT established.
**Critique:** one case study; the filter here is a D1-trend label rather than a volatility gate, but the mechanism applies to any gate (including item 1's and item 5's).
**Survives costs?** This is a method, not a trade — worth adding to our acceptance battery next to falsify/buildalpha; it costs nothing extra at backtest time and stops a placebo filter from shipping.
**Next step:** TradeLab re-uses the placebo test for our gate drafts (run base without the gate, label entries, permute labels).
**File:** (none)

## 5 · NOT-TO-TRADE · The expansion gate on daily BTC removed the best Donchian entries
**Rules:** BTCUSDT daily, Aug 2021–Aug 2026; long close above 20-bar Donchian upper, exit close below lower, 100% of equity, one position, 0.1% taker fee modelled. Variant adds the gate: entry requires ATR(14) > SMA(20) of ATR (volatility expansion).
**Source:** "ATR Strategy Backtest on Bitcoin: Does Volatility Filtering Improve Entries?", CoinQuant (https://www.coinquant.ai/blog/atr-strategy-backtest-on-bitcoin-does-volatility-filtering-improve-entries).
**Evidence:** unfiltered +118.33%, PF 1.45, WR 50%, 24 trades, MaxDD 48.6%, fees $1,005 → gated +19.74%, PF 1.21, WR 50%, 16 trades, MaxDD 46.0%, fees $76. The gate removed 8 of 24 trades evenly (WR unchanged) and the removed trades were the best (avg win $3,171 → $1,434); breakouts from quiet, low-ATR bases were the early entries into the strongest trends, so the "wait for expansion" filter bought confirmation after the move.
**Critique:** 5 years, one instrument, long-only; windows with trends starting from compressed bases dominate this test — the exact mirror of the NQ-1H story (item 1).
**Survives costs?** Our BTC costs (~30 USD/side) are smaller than the 0.1% modelled; the direction of the result is cost-independent: the gate hurt. Supports "trade the quiet-base break", not "wait for expansion" on crypto.
**Next step:** if any gate is tested on BTCUSD, test both threshold directions (entry-weighting toward quiet periods) rather than only the expansion side.
**File:** (none)

## Good places for future searches
- https://statoasis.com/post/volatility-filters-that-work-boost-strategy-performance-of-rsi2 : filter studies with matched pairs, mirror tests and a coverage floor; frictionless but honest.
- https://www.anupshinde.com/breakout-continuation-backtested/ : with/without baseline + gated rerun on the same engine; model for how to report a filter's marginal effect.
- https://www.fractiz.com/strategies/pattern-rotation/ : parameterized backtest widgets (NQ/ES/GC, H1–D) with exact defaults.
- https://www.mql5.com/en/articles/23665 : plain-fetch article with strategy-tester output, placebo code (FilterEdgeAnalyzer.mqh) and a worked case.
- https://www.coinquant.ai/blog/atr-strategy-backtest-on-bitcoin-does-volatility-filtering-improve-entries : with/without gate on the same rule, fees modelled.
- https://strat-forge.com/blog/atr-breakout-backtest-results : walk-forward family studies that publish full kill lists (27 configs, long and short).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `vol_gated_donchian` (strategy): Imported: `strategies/vol_gated_donchian/v1.tsf.yaml`, untested; the Lab tests it by itself
