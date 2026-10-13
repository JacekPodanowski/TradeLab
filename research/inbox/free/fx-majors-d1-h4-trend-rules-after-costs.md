# fx-majors-d1-h4-trend-rules-after-costs

Searched: web search + QuantInsti, RIP Backtest, StratForge, trade-forex.info. Result: 5 items. Blocked or empty sites: none new.

## 1 · STRATEGY · FX time-series momentum, 63/126/252-day daily lookback, executed on H4 (EURUSD, USDJPY)
**Rules:** Long while the cumulative return over the past N daily bars is positive, short while negative (N = 63 / 126 / 252). Signal is daily; source rebalanced always-in. Stop: none in source (our draft adds a 4-ATR disaster stop, re-entry next bar while the sign holds). Filters: none. Timeframe: D1 signal. Symbols: EURUSD, USDJPY (the two that survived; the study ran 7 majors).
**Source:** Max Di Franco, "Trend-Following Strategies in Major Currency Markets: A Walk-Forward Validation Study", QuantInsti EPAT project, 2026 — https://www.quantinsti.com/articles/trend-following-strategies-major-currency-markets-epat-project/
**Evidence:** Stooq FX + FRED rates, 2000-2026 price history, tested 2003-2025 as 23 rolling walk-forward folds (3-year train / 1-year test, stepped yearly; parameters picked by neighbourhood-stability, never from fold results). Costs: transaction cost on every position change + swap from interest-rate differentials; no slippage. Out of 21 strategy-pair combos only 2 cleared Sharpe 0.5, both TSM: USDJPY 0.78, EURUSD 0.54. Next best: GBPUSD breakout 0.31, NZDUSD 0.20, USDCHF MA 0.19, USDCAD 0.14, AUDUSD 0.09. Overall OOS Sharpe across all combos 0.14. Best portfolio (equal-weight of each pair's best strategy) 0.43, under the 0.5 bar. Crisis alpha: best strategy risk-parity averaged +6.20% across the 2008/2020/2022 crises (COVID p=0.039). Leverage hurt at every level (1x optimal).
**Critique:** Author is an EPAT student, not peer-reviewed; no slippage modelled, execution assumes close fills; the "holdout" windows overlap the training data of later folds; parameter selection, while stability-based, still searched a grid (3 lookbacks x 4 vol targets x 7 pairs). The two winning pairs are the classic funded-carry pairs, so part of the "trend" PnL may be swap drift, and the study's own conclusion is "limited tradeability".
**Survives costs?** Marginal at best. TSM has the fewest position changes of the three families, so costs bite least, but our FX round trip (EURUSD ~0.11 pip total spread+commission+2x slippage; USDJPY ~0.0165 price units) plus nightly swap is a real drag the source only partly modelled (no slippage). Expect well under the study's 0.54-0.78 Sharpe, but it is the only positive OOS edition of this whole family, so it is worth one test.
**Next step:** Run the draft on EURUSD and USDJPY; test each lookback in `evolution.tune`; compare against a random-entry placebo of the same hold length. Also test the MA-crossover and 20/40/60-day channel rules from the same study as controls.
**File:** strategies/fx_tsmom_d1/v1.tsf.yaml

## 2 · FORMATION · Daily time-series momentum sign-flip continues (EURUSD, USDJPY)
**Rules:** Detect the H4 bar on which the daily momentum flips sign — close crosses above its level N daily bars ago (long) or below it (short). Claim: price moves with the new sign over the next ~30 H4 bars. Same study as item 1.
**Source:** Q1 source above (QuantInsti EPAT, Max Di Franco).
**Evidence:** The study's mechanism; the always-in strategy tested positive OOS on USDJPY/EURUSD (0.78 / 0.54 Sharpe, net of swap and per-change transaction cost, 23 walk-forward folds). No event-level study published, so the event claim itself is untested.
**Critique:** The event form is a weaker test than the always-in portfolio (it drops the time-in-market benefit and the monthly persistence); the sign flip is a rare event, so trade counts may be low; the study's edge is partly regime-driven (strong-trend regimes, not flat markets).
**Survives costs?** A single trip per sign flip is cheap relative to the multi-week horizon, so the event version is easier to clear than the strategy; but the source gives no event counts, so treat as unproven.
**Next step:** Count events and measure the forward 2-ATR hit rate vs matched random bars; if a 30-bar horizon is too long, sweep 10-30 bars.
**File:** formations/fx_d1_momentum_signflip.yaml

## 3 · NOT-TO-TRADE · Six classic strategies on four FX majors, H1 (EURUSD, GBPUSD, USDJPY, AUDUSD)
**Rules:** RSI(2) Dip Buyer (long entry window 10:00-16:00 NY); Supertrend (ATR 10 x 3, "ST60"); Donchian Channel Breakout (20-bar high entry, 10-bar low exit); Bollinger Band Reversal (20, 2); RSI Divergence; MACD Crossover (12,26,9). Each in 4 variants (long/short or long-only, simple exit or fixed stop+target), long/short-only are identical to the ES versions, default settings, nothing tuned for FX.
**Source:** RIP Backtest, "Six Strategies, Four Currency Pairs" — https://ripbacktest.com/posts/fx-six-strategies-four-pairs/ (rules frozen pre-test in https://ripbacktest.com/posts/fx-six-strategies-four-pairs/fx_spec.md)
**Evidence:** Spot FX, 1-min bid history from an IC Markets MT4 demo, NY time, 2004 to late Sep 2026; split dev 2004-2012 / val 2013-2019 / holdout 2020-2026 (holdout flagged as already used). Cost ~1.0 pip round trip (1.2 USDJPY), applied to every trade. 96 variants, 0 cleared all six gates (PF>=1.2 val; >=50 trades/period; dev t-stat >=2.5; above the 95th pct of a state-matched random control; positive without the 10 best trades; holdout positive). 347,256 trades: +125,671 pips gross, -238,575 pips net; 65 variants positive before costs, 30 after; highest dev t 1.61. Donchian 16 variants: 9 positive before, 6 after. Supertrend 16/16 before costs but no gate pass. Bollinger 0/16 after costs.
**Critique:** Author's own study, with a fixed pre-test spec and a random control — unusually honest, but the holdout was already seen in an earlier test, and the 1-pip cost is a single mid assumption (early spreads were wider, flattering dev). The 4 pairs share signals, so "96 tries" is fewer independent chances than it looks.
**Survives costs?** No. This is a direct, dated, multi-pair replication of the exact rule family our topic asks about, and costs turn a positive gross into a large net loss. Reason not to re-test Donchian/Supertrend/MACD/RSI2/Bollinger on FX majors at H1.
**Next step:** Do not test H1 versions. If any one is retried, retry only on H4/D1 context and require it to beat this page's gates.

## 4 · NOT-TO-TRADE · ATR volatility breakout on EURUSD H4
**Rules:** Volatility breakout: enter on a close beyond the open +/- a multiple of ATR (ATR-scaled breakout band); 27 configurations; fixed stop/target brackets, longer-hold variants included.
**Source:** StratForge, "ATR Volatility Breakout Backtest Results" — https://strat-forge.com/blog/atr-breakout-backtest-results
**Evidence:** EURUSD H4, 13 years, 2.0-pip round-trip cost. 0 of 27 configurations survived; 23 of 27 had negative expectancy; the longer the hold, the worse the result (costs and mean reversion dominate). No OOS split reported and no published trade logs.
**Critique:** Vendor research page (StratForge sells services), no reproducibility artifacts, config grid undisclosed; but the direction of the finding (worse with longer holds, near-zero survival) matches the independent RIP and trade-forex results.
**Survives costs?** No — 2 pips on EURUSD H4 volatility breakouts is more than the breakout's average edge in every configuration tested.
**Next step:** Skip EURUSD H4 volatility breakout; if pursued, only with a trend/regime filter and at lower trade frequency.

## 5 · NOT-TO-TRADE · 12-month (252-day) time-series momentum on seven FX majors, D1
**Rules:** Long if the 252-day return is positive, short if negative (monthly rebalance implied); same TSM family as items 1-2.
**Source:** Trade-Forex.info, "TSMOM 12-Month" — https://trade-forex.info/forex-strategies/tsmom-12-month/
**Evidence:** 7 pairs (incl. EURUSD, GBPUSD, USDJPY, USDCHF, AUDUSD), Jan 2025-Sep 2026, 42 runs, costs modelled at a base and a stress level. Almost all runs negative after costs: EURUSD -0.93% base / -1.22% stress; GBPUSD -0.05% / -0.30%; USDJPY -0.02% / -0.20%; USDCHF +0.01% / -0.89%; AUDUSD -0.09% / -0.44%. No pair cleared a positive screen in both cost scenarios. This revisits the failed `tsmom_12m` line: same 12-month sign rule, now on FX majors with a two-cost stress test; the new evidence is the swap-heavy, recent (2025-26) sample where trend has been weak, complementing the 2003-2025 QuantInsti result (items 1-2) rather than contradicting it — both show thin-to-negative net edge outside USDJPY/EURUSD.
**Critique:** Short window (21 months) and vendor blog, no gate list or trade logs; a bear/range FX year is a hard test for TSM, so absence of edge here is not proof against the longer OOS result.
**Survives costs?** No, at this lookback and sample. Use as the near-term cost cross-check on item 1, not as a standalone verdict.
**Next step:** When item 1 is tested, split the result by calendar year to see whether 2025-26 is the regime that kills it.

## Good places for future searches
- https://ripbacktest.com/markets/fx/ — the frozen FX spec (fx_spec.md) + per-pair trade logs; the six-strategies page is a template for cost-honest, gate-based FX backtests.
- https://www.quantinsti.com/articles/trend-following-strategies-major-currency-markets-epat-project/ — 23-fold walk-forward TSM/MA/breakout study with swap costs and full sensitivity/leverage tables.
- https://github.com/Mohammed-AB/forex-strategy-lab — seen in search results, not opened: 10 strategies x 5 FX pairs x sessions with IS/OOS Sharpe and a cross-pair gate.
- https://github.com/chu-siang/Quantitative_trading_EUR-USD — seen in search results, not opened: SMA/TripleCross on EURUSD; verify costs before trusting its Sharpe numbers.
- https://strat-forge.com/blog/ — seen only on the one ATR-breakout page; vendor research, treat numbers as unverified.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `fx_tsmom_d1` (strategy): Imported: `strategies/fx_tsmom_d1/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `fx_d1_momentum_signflip` (formation): Imported: `formations/fx_d1_momentum_signflip.yaml`, untested; the Lab tests it by itself
