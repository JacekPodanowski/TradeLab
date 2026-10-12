# fx-majors-h4-d1-trend-and-reversal-rules

Searched: GitHub MQL5/Python FX repos (EarnForex Spike-Trader/Binario/Heiken-Ashi-Naive, mr-scrooge-v6, edgefindr, price-trap-backtester), ripbacktest.com, search-snippet aggregators (validatedstrategies, indicatoredge). Result: 5 items. Blocked or empty sites: validatedstrategies.com (whole host answers 404; numbers only via snippet), quantifiedstrategies.com (reCAPTCHA).

## 1 · STRATEGY · Spike Trader spike fade

**Rules:** H4 (source was USDCAD D1; the EA is timeframe-agnostic). SELL when the bar's high is above the highest high of the 3 preceding bars AND `(high-high[1])/high[1] >= 0.003` AND the close sits in the lower half of the bar (`(close-low)/(high-low) <= 0.5`); BUY the exact mirror (low below the 3 preceding lows, `(low[1]-low)/low[1] >= 0.003`, close in the upper half). The source has **no stop and no target**: hold 11 bars, and reverse when the opposite spike fires (the hold timer resets on a same-direction spike). Filters: none. Symbols: originally USDCAD daily; we run the 5 majors.
**Source:** EarnForex, Spike-Trader — `SpikeTrader.mq5` (Currency Trader magazine, 2012): https://github.com/EarnForex/Spike-Trader
**Evidence:** README claims long-run profitability on USDCAD daily but gives no trade count, PF, win rate, or cost model; nothing reproducible. Unknown period length.
**Critique:** no stop = unbounded tail risk (I added a wide 5-ATR protective stop only because our engine requires a stop — the source has none); a 0.3% single-bar spike is rare, so trade count may be thin; the EA is timeframe-agnostic, not an H4/D1 thesis, and its parameters were chosen on one pair. Timeframe mismatch is the main risk.
**Survives costs?** A 0.3% spike on a ~1.35 quote is ~40 pips, about 25x USDCAD's round trip (0.00016 ≈ 1.6 pips), so the entry cost is small; with no real stop, a handful of large adverse holds dominate. Unknown until tested.
**Next step:** run on H4 across the 5 majors, 10Y after costs; report trades and R per trade, and test the reverse-on-opposite-spike exit as written.
**File:** strategies/spike_fade/v1.tsf.yaml

## 2 · FORMATION · Low-volatility prior-day breakout ("Hermes")

**Rules:** when yesterday's daily range is at most 50% of ATR(14) (D1), a break of yesterday's high or low is claimed to run about twice the stop. The source trades it as a buy-stop at yesterday's high + 1 pip / sell-stop at yesterday's low - 1 pip, stop the opposite extreme, target 2R, orders standing for the day.
**Source:** Forexiation blog, "Hermes" low-volatility daily breakout (2012): http://forexiation.blogspot.com/2012/09/hermes-low-volatility-daily-breakout.html
**Evidence:** 2001–mid-2012, 1,203 trades over 8 pairs (EURUSD, GBPUSD, AUDUSD, USDCAD, USDJPY, EURJPY, EURGBP, USDCHF), 40.9% win rate, PF ~1.26 after Pepperstone spread (1.2 pip EURUSD / 1.6 GBPUSD); manual Forex Tester tick backtest; ~8 trades/month; no slippage, no swap, no out-of-sample.
**Critique:** This revisits two of our rejected lines, plainly: `pdh_pdl_break_continuation` (breaks of yesterday's high/low ran no further than random, excess -0.02R on 15,641) and `nr7_breakout` (after compression price moved the other way, excess -0.02 ATR). The only new element is the `range <= 0.5 ATR` filter plus a fixed 2R bracket, on a manual backtest with no costs or OOS.
**Survives costs?** EURUSD round trip ≈ 0.00011 (~1.1 pip); the source assumed a comparable spread but ignored slippage and swap, so its PF 1.26 is optimistic, and our own prior-day-break tests were already negative.
**Next step:** test only whether the `<= 0.5 ATR` filter rescues the rejected prior-day breakout (formation, 1-ATR stop, 2-ATR target): does the filter lift excess above +0.1 ATR? If not, retire the line.
**File:** formations/low_vol_prior_day_break.yaml

## 3 · NOT-TO-TRADE · Classic FX-major systems on H1 after real costs

**Rules:** 6 systems (RSI(2), Supertrend, Donchian(20), Bollinger reversal, RSI divergence, MACD) x 4 pairs (EURUSD, GBPUSD, USDJPY, AUDUSD) x 4 directions = 96 variants; H1 bars, entry at the signal bar's close, ATR stop, symmetric bracket.
**Source:** ripbacktest.com, "FX study: six strategies on four currency pairs": https://ripbacktest.com/posts/fx-six-strategies-four-pairs/fx_spec.md
**Evidence:** H1, 2004–2026, ~1 pip round-trip cost charged; **0 of 96 variants passed** the net-profit + minimum-trades gate; a matched random-entry control beat most variants.
**Critique:** H1 not H4/D1; one author; each family's stop/target may be under-fitted; but the breadth of 96 and the random control make it strong evidence.
**Survives costs?** No — every variant lost after ~1 pip.
**Next step:** stop re-testing these families on FX majors on H1; if revisited, only on H4/D1 with the same cost gate.

## 4 · NOT-TO-TRADE · "Pullback in trend" on FX majors (H4 trend / H1 pullback / M15 entry)

**Rules:** H4 trend, H1 pullback to the mean, M15 trigger candle, stop beyond the pullback, ~2R target, 4 FX majors.
**Source:** validatedstrategies.com/strategy/TPP (host answers 404 for every path; the numbers reach us only as a search snippet — unverified).
**Evidence:** 2018–2026, 1,763 trades, PF 0.803 (-36.2%), every pair negative, worst out-of-sample. Unverified snippet.
**Critique:** the page cannot be opened; rules and parameter choices are not fully specified — treat as an unverified claim.
**Survives costs?** No.
**Next step:** none; treat the H4-pullback archetype as dead.

## 5 · NOT-TO-TRADE · Predicting direction on FX majors at all

**Rules:** 8 years, 18 pairs, 100+ strategies, 50+ indicators, every setup run as a "shadow" first. The author's one falsifiable finding: direction cannot be predicted; what survives is pricing the room (a range-sized wide stop, 40/50/60 pips) and refusing to give a winner back (a ratchet: engage at +7.5 pips -> lock +6, trail 2–10). Python, OANDA, live.
**Source:** BrockStar3540, mr-scrooge-v6: https://github.com/BrockStar3540/mr-scrooge-v6
**Evidence:** a practice account went $100k -> $15,598 (-84%) across the v1–v4 directional eras; the promoted ratchet config's pre-registered 100-trade practice forward test was +10.54% (90% win, max DD -10.1%, spread paid), but the live real-money account is -$1,270 (-50.8%) over 712 trades; all broker-verified.
**Critique:** one account, config evolved across versions, no out-of-sample split; the practice win and the live loss contradict each other.
**Survives costs?** Directional entries do not; the wide-stop ratchet is the only candidate we have not tested and it is not yet profitable live.
**Next step:** do not chase directional entries on FX majors; if anything, borrow only the range-sized stop + ratchet exit and try it as a skin on a signal that already clears costs.

## Good places for future searches
- https://github.com/EarnForex/Spike-Trader (also Binario, Heiken-Ashi-Naive): small MQL5 FX systems, rules in the code, not on our failed lists.
- https://ripbacktest.com/posts/fx-six-strategies-four-pairs/fx_spec.md: controlled, cost-charged FX studies; gold posts already used.
- https://github.com/BrockStar3540/mr-scrooge-v6: broker-verified track record, cost/fill truth, promote/demote governance.
- https://github.com/Grahamovernightly/edgefindr: intraday harness with prior-day/session levels and acceptance-gate docs (SUPPORTED_SURFACE, SCORING_DEFAULTS).
- https://github.com/NadirAliOfficial/price-trap-backtester: H1 range + M15 engulfing + 61.8% fib limit entry, 13 pairs, MQL5+Python — limit entries are outside our vocabulary, so no draft.
- https://www.indicatoredge.io: USDCAD D1 indicator scan; Fisher Transform top (Sharpe 0.74, 554 trades, 23.8y, incl. costs) — lead.
- https://www.quantinsti.com/articles/trend-following-strategies-major-currency-markets-epat-project/: FX trend walk-forward 2003–2025 (daily, carry-driven) — lead.
- https://validatedstrategies.com: whole host fetch-blocked (404); snippet-only, treat unverified.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `spike_fade` (strategy): Imported: `strategies/spike_fade/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `low_vol_prior_day_break` (formation): Imported: `formations/low_vol_prior_day_break.yaml`, untested; the Lab tests it by itself
