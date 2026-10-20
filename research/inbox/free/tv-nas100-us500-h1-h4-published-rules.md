# tv-nas100-us500-h1-h4-published-rules
Searched: TradingView listings and script pages, PineScriptForge NQ/ES backtest pages, dev.to. Result: 5 items. Blocked or empty sites: thinkmarkets.com (403).

## 1 · STRATEGY · Elder Ray Bull/Bear Power trend (NAS100/US500, H1/H4)
**Rules:** long when EMA13 is rising and Bear Power = low − EMA13 is negative but rising; short when EMA13 is falling and Bull Power = high − EMA13 is positive but falling. Exit at the EMA trail: long when close < EMA13, short when close > EMA13 (the source's second exit, "divergence", is undefined, so only the trail is coded). Symbols NAS100, US500 (source: NQ/ES futures), H1 and H4, both sides, no session window. Engine-required safety stop 6×ATR(14) — the source has no fixed stop.
**Source:** PineScriptForge, NQ Elder Ray backtest, https://pinescriptforge.com/nq/elder-ray-bull-bear/backtest
**Evidence:** Jan 2023–Mar 2026 NQ: 304 trades, 50.7% win, PF 2.50, max DD 3.1%, net $40,422 on $10,000. ES on the same page: 53.7% win, PF 1.68. Costs stated: $4.50 round-trip commission + 1 tick slippage per side, fills at the next bar's open. No out-of-sample or live.
**Critique:** the site sells an AI Pine generator plus a prop-firm affiliate table; nothing published lets anyone reproduce the numbers; several rows carry Sharpe exactly 2.50 (reads as a cap) and trade counts 304, 342, 646 are exact multiples of 17 — the table looks synthetic; a 2023–2026 window starts at a trend low, which flatters trend rules; our exit drops the source's undefined "divergence" exit.
**Survives costs?** If PF 2.50 were real, yes by far: our round trip ≈ 2.0 pts (NAS100) is the same scale as the futures model ($4.50 + ticks). But the number is unverifiable and only 3.2 years — treat as a hypothesis for our own 10Y.
**Next step:** run the file as-is on NAS100/US500 H1/H4; compare our PF/WR to the claim; if entries are frequent and it still fails, the divergence exit (missing) is the next thing to pin down with the author.
**File:** strategies/elder_ray_bull_bear/v1.tsf.yaml

## 2 · STRATEGY · Chande Kroll Stop trend, long-only (US500/NAS100, H1)
**Rules:** long when close crosses above the low stop (lowest low of 21 bars + 3×ATR(10)) and close > SMA(21); exit when close falls below the high stop (highest high of 21 bars − 3×ATR(10)). Long only, no target; engine-required safety stop 10×ATR(14) sits behind the channel exit (the source has none; its risk_mult 5 only sizes positions). Symbol US500, NAS100 (source tested SPX), H1.
**Source:** PineIndicators, Chande Kroll Stop (open source), https://www.tradingview.com/script/GoHLj2XP
**Evidence:** the page states its cost settings (commission 0.01, slippage 3 ticks, $1,000 capital) but publishes no results at all — no trade count, no period, no PnL; the only claim is that the settings are "optimal" on SPX H1.
**Critique:** a claim of optimality with zero numbers is marketing, not evidence; the mechanism is the donchian/turtle channel-breakout family this lab already rejected (donchian_trend and six follow-ups; known.md shows gates and filters don't rescue it) — the ATR-offset stops and the SMA21 filter are the only new differences; long-only with no target means every trade rides until the opposite buffer.
**Survives costs?** Unknown — nothing to judge. US500 round trip ≈ 1.1 pts vs multi-point H1 swings means a single trend trade can pay costs many times over, but entries (a move 3 ATR past the 21-bar low) are rare and whipsaw exits are wide; only a test answers it.
**Next step:** run on US500/NAS100 H1; if the pre-import year gives <100 trades, widen only via the file's params (stop_len/atr_mult); if it shares the family's failure, retire the family, not the variant.
**File:** strategies/chande_kroll_trend/v1.tsf.yaml

## 3 · RULE · A one-index vendor backtest does not transfer to the other index
**Rules:** on one site, same period and same stated costs, the same strategy's post-cost result moves sharply between NQ and ES: Elder Ray PF 2.50 → 1.68 (win 50.7% → 53.7%), Ichimoku 2.14 → 1.38 (win 48.2% → 41.4%), TSI crossover 1.26 → 0.91 (win → 39.5%). ES figures appear as cross-link tooltips on the NQ pages. Usable fact: a single-index published number overstates our other index; demand both before bringing a STRATEGY item.
**Source:** PineScriptForge NQ backtest pages (https://pinescriptforge.com/nq/elder-ray-bull-bear/backtest, https://pinescriptforge.com/nq/ichimoku-cloud/backtest, https://pinescriptforge.com/nq/tsi-crossover/backtest), Jan 2023–Mar 2026, costs $4.50 RT + 1 tick/side stated.
**Evidence:** six PF/win pairs across three strategies on both indices, all from one published table family with a stated cost model.
**Critique:** one source's internal comparison; the tooltips may summarize a different period than the NQ table, and param fitting differs by symbol — but the direction (edge shrinks or flips on the twin index) is exactly what cross-symbol optimism looks like.
**Survives costs?** n/a (a rule about reading sources): its practical form is "a published PF near 1–2 on one index should be expected below 1–2 on ours."
**Next step:** apply to every future one-symbol vendor number; prefer sources that publish both indices.

## 4 · LEAD · Lorentzian Classification Strategy (US500, H1)
**Rules:** long when close > EMA200 and the kNN Lorentzian classifier (jdehorty's 8-feature nearest-neighbour with Lorentzian distance + kernel-regression filters) prints a buy; short mirror. Management: ATR stop, breakeven at 1R, take profit 3:1 on half, remainder held to the model's sell signal or a SuperTrend bearish flip. Risk 2.5%/trade. US500 H1, Pepperstone data.
**Source:** StrategiesForEveryone, Lorentzian Classification Strategy (open source), https://www.tradingview.com/script/SfyBCHIJ
**Evidence:** backtest context stated: 2022-07-19 → 2023-04-14, US500 1H, commission 0.03% per side; no trade count and no PnL/win rate in the description (the script's Strategy Report tab, not opened, may hold them). 9 months only.
**Critique:** the entire edge is the black-box classifier — not in our vocabulary (no kNN, no arrays/kernel machinery), so no file; the wrapper (EMA200 filter, ATR stop, 3:1 partial) is expressible but nothing to attach it to; the SuperTrend half-exit overlaps a failed family; 9 months at Pepperstone with no stated result.
**Survives costs?** unknowable without numbers; 0.03%/side ≈ 0.06% round trip (≈2–3 S&P points) is heavier than our ≈1.1 pts, so costs wouldn't be the blocker — the missing classifier is.
**Next step:** only worth a deeper look if the engine gains classifier machinery; meanwhile the Strategy Report tab of this page is the cheapest place to get real trade counts for US500 H1.

## 5 · LEAD · Phase Oscillator Momentum Strategy (NQ, 10-minute)
**Rules:** oscillator = 3-period EMA of (close − EMA21) / (3×ATR(14)) × 100; long on cross above +100, short on cross below −100; new entries only 09:30–11:00 New York; exit on the opposite cross (flip inside the window); everything flat at 16:00 New York; no stop or target; fills at the next bar's open. NQ, full Globex session.
**Source:** DefinedEdge, Phase Oscillator Momentum Strategy, https://www.tradingview.com/script/bwmZOabG-Phase-Oscillator-Momentum-Strategy/
**Evidence:** report settings stated honestly: $100k, 1 contract, commission $2.10/side, slippage 1 tick (0.25 pt) per fill, next-bar fills, no lookahead, "well over 100 trades" on NQ 10-minute history. No PnL, win rate or PF published.
**Critique:** only the report's settings are given, never its results; the ±100 threshold is admitted to be tuned for NQ 10-minute; the author labels the switches unvalidated out of sample; costs are stated per fill, which is more honest than most — but with no numbers it proves nothing either way.
**Survives costs?** unknowable (no results). Its cost model ($4.20 + 2 ticks round trip) is the same scale as ours (NAS100 ≈ 2.0 pts), so if results appear they'd be directly comparable.
**Next step:** blocked on vocabulary — the core is an EMA of a derived ratio series (EMA of (close−EMA21)/ATR), which indicators can't nest, and M10 isn't one of our bar sizes; port only if both change.

## Good places for future searches
- https://www.tradingview.com/script/SfyBCHIJ — the description page states US500 1H + commission but no results; its Strategy Report tab (not opened) likely has trade counts/PnL for this and sibling scripts.
- dev.to/moonthetrain — ports of the most-boosted TV strategies re-run on real ticks with broker costs (author page opened; article bodies not). Search snippets showed Gold H4 PF 1.97 on 267 trades and losing NZDUSD runs; check for index (US500/NAS100) ports before citing numbers.
- pinescriptforge.com — the /es/ equivalents of the NQ backtest pages (link targets visible on the opened NQ pages) hold each strategy's second index; same trust caveats as item 1/3.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `elder_ray_bull_bear` (strategy): Imported: `strategies/elder_ray_bull_bear/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `chande_kroll_trend` (strategy): Imported: `strategies/chande_kroll_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
