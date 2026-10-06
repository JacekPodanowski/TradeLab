# tv-strategies-scan
Searched: TradingView script pages (strategies, XAUUSD, CPR, Camarilla, Heikin-Ashi), GitHub Pine repos, strategy-list blogs. Result: 22 NEW items — none of them on `failed.md`, none already in `known.md`, none repeated from `repo-trading-platforms-scan`. Blocked or empty sites: thinkmarkets.com article (JS shell only, no content); `tradingview.com` fetched plain, no block.

## 1 · STRATEGY · Gold Futures Prop-Firm Strategy (GC) — session-regime, long-only
**Rules:** GC 5–15m, longs only (shorts removed as unprofitable). NY AM 08:30–11:30 ET trend mode: ADX>30, price>200EMA, EMA21×EMA55 cross or break of 20-bar high, volume>1.4×SMA(20), max 2 trades/session. NY PM 11:30–15:00 and Asia 18:00–02:00 mean-reversion mode: ADX≤30, close<lower BB(20,2), RSI<25. Stop 1.7×ATR(14), trail after +1.0×ATR, daily loss cap, news blackouts, no pyramiding.
**Source:** mattkelly914, TradingView, open-source, https://www.tradingview.com/script/7fdK8QOM-Gold-Futures-Prop-Firm-Strategy-GC-1-18-2026
**Evidence:** no period/trade count/WIN-rate published; rules and defaults are in the code. Costs: not stated in the description.
**Critique:** no numbers at all — the "prop firm" framing is marketing; RSI<25 + lower-BB buy is a dip-buy in Asia/PM that our failed reversion families keep failing.
**Survives costs?** unknown; the NY-AM trend leg with ATR trail is the only part that could.
**Next step:** test the NY-AM trend leg alone vs the PM/Asia dip leg alone on XAUUSD M5–M15 with full costs.

## 2 · STRATEGY · Camarilla H3/L3 fade (H4/L4 breakout) — pivot levels
**Rules:** from prior day H/L/C: H3/L3 = counter-trend entries (short H3, long L3) with stop just beyond H4/L4; close beyond H4/L4 flips to trading *with* the break. Levels: multiplier 0.0916/0.183/0.275/0.55.
**Source:** HPotter "Camarilla Pivot Points V2 Backtest" (strategy), https://www.tradingview.com/script/MXkclJVM-Camarilla-Pivot-Points-V2-Backtest/ ; rules text at https://www.tradingview.com/scripts/camarilla
**Evidence:** script exists for backtesting; no published period/trades/WR in what we read.
**Critique:** untested here; note round-number reaction (K-gold-002/K-liquidity-001) failed, but *derived* pivot levels are a different claim — no evidence either way yet.
**Survives costs?** plausible only with wide intraday range relative to spread (XAUUSD/NAS100, not EURUSD).
**Next step:** test H3/L3 fade vs H4/L4 breakout as two separate formations, 50-50 stop beyond level, on XAUUSD and NAS100 M15.

## 3 · RULE · Narrow CPR ⇒ trend day (wide CPR ⇒ range day)
**Rules:** classify each session at its open by prior-day Central Pivot Range width (PP=(H+L+C)/3, BC=(H+L)/2, TC=2·PP−BC): narrow CPR → trade trend-continuation setups that day, wide CPR → mean-reversion or no trade. Score day as trending by directional efficiency (close-away-from-open / range).
**Source:** AuctionFoundry CPR session dashboard, TradingView (fr.tradingview.com/scripts/cpr, it.tradingview.com/scripts/cpr); concept Frank Ochoa, *Secrets of a Pivot Boss*.
**Evidence:** panel reports trend-day hit rate for narrow-CPR vs base rate with Wilson 95% lower bound — computed live, not published as a backtest result we could read.
**Critique:** no number quoted; CPR width thresholds are arbitrary; nothing about costs.
**Survives costs?** it is a filter, not a trade — free to test, only saves/loses opportunity cost.
**Next step:** measure trend-day probability and day-range by CPR-width decile on all 7 symbols; if monotone, use as a regime gate on existing formations.

## 4 · FORMATION · Three-candle reversal at a daily pivot after the NY open (Sneaky Pivot)
**Rules:** draw four daily pivot levels (method of a futures day trader named Doug); after the New York open, mark a three-candle reversal pattern *at those levels*; optional rule set: same three candles any time of day (CryptoBosh version, shown on Bitcoin).
**Source:** "Sneaky Pivot: 4 Lines + 3 Candles [HR]", TradingView, https://www.tradingview.com/scripts/supportandresistance/
**Evidence:** none read — description only, no period/trades.
**Critique:** candle-reversal patterns at extremes failed before (key_reversal_bar, pin_bar, engulfing); the new ingredient is *level + time conditioning*. Rules are partly subjective as described ("reversal pattern") — must be coded objectively first.
**Survives costs?** unknown, a 3-candle fade is short-horizon so spread matters a lot.
**Next step:** define the 3 candles exactly from the source, test only at pivot levels vs at random levels as a control.

## 5 · STRATEGY · Golden Trident — swing-anchored VWAP trend (XAUUSD daily, long-only)
**Rules:** long-only, D1 XAUUSD: track swing highs/lows for trend direction; re-anchor a VWAP at every structural trend change; use that anchored VWAP as the adaptive fair-value line for entries along the trend (not a MA cross).
**Source:** blitz_locked, https://in.tradingview.com/script/Eq4kPrrJ-Golden-Trident-Swing-Anchored-VWAP-Trend-System/ (684 likes)
**Evidence:** none read — description only.
**Critique:** swing labelling finalises late (see item 6's repaint warning, same family); D1 trend holds pay swap on our CFDs; no numbers.
**Survives costs?** depends entirely on hold length — swap will eat multi-day gold holds; check before testing.
**Next step:** read the source for the swing-definition and entry trigger, then test the anchored-VWAP pullback entry on D1/W1 with swap in the cost model.

## 6 · STRATEGY · Dynamic Swing Anchored VWAP STRAT (pivot-to-pivot) — repainting
**Rules:** pivot-to-pivot anchored VWAP: enter long on bullish structure (HH/HL), close on bearish structure (LH/LL); volatility-adaptive; Pine v6.
**Source:** PineIndicators × Zeiierman, https://in.tradingview.com/script/gjFSGRCo-Dynamic-Swing-Anchored-VWAP-STRAT-Zeiierman-PineIndicators/ (2.6k uses)
**Evidence:** none; author states plainly: **the swing labels are finalised after enough bars print, so labels are not real-time and it repaints.**
**Critique:** repainting = backtest numbers unobtainable from it as published; entries assumed at a level that only existed in hindsight.
**Survives costs?** cannot be judged until rewritten with confirmed pivots.
**Next step:** steal the *idea* (VWAP re-anchored at confirmed swings), force pivot confirmation (e.g. 5-bar right margin), re-test non-repainting.

## 7 · STRATEGY · AutoFib Breakout — Fibonacci-extension continuation for uptrends
**Rules:** for assets in a long-term uptrend (built for gold): on D1/3D/W, enter long on a breakout confirmed by trend filter, target projected Fib extensions, with a risk-managed exit system (partial/beach logic described, exact numbers in source).
**Source:** SupertradeOfficial, https://in.tradingview.com/script/jQ1AzxPt-AutoFib-Breakout-Strategy-for-Uptrend-Assets/ (112 likes)
**Evidence:** none read — description only.
**Critique:** swing-horizon (days–weeks) → swap + overnight financing on our CFDs; long-only in a gold bull sample = survivorship of one regime.
**Survives costs?** doubtful for a 2021-2026 gold-only sample; needs a regime where the trend filter fails to be meaningful.
**Next step:** low priority — only if the swing book is being considered; check swap first.

## 8 · STRATEGY · Real Strength Scalper (M5, ROC × volume × ADX composite)
**Rules:** M5, one position at a time, long and short. Histogram = ROC(N) × (volume/MA volume) × (ADX scaled around 20), EMA-smoothed. Long if: histogram>+1.0 and rising, ADX>14, DI+>DI−, volume ratio>1.2×avg, optional fast SMA(30)>slow SMA(60). Exit: if SMA still agrees, exit when histogram crosses 0 past ±0.8; if SMA flipped against, exit when histogram drops ≥25% from its trade peak; hard stop 1%; min hold 3 bars; after a stop-out, no re-entry until histogram returns to 0.
**Source:** wielkieef, open-source, https://www.tradingview.com/script/iCRFM0LS/ — defaults: commission 0.04%, slippage 3 ticks, orders on close, 3% equity, no pyramiding.
**Evidence:** no period/trade count published; explicitly labelled "educational, not a turnkey system"; costs are modelled in the defaults (a rarity).
**Critique:** 4 coupled gates → few trades; "orders on close" fill convention is the optimistic one (see the entry-fill audit in researcher.md); 0.04% commission may understate our CFD round trip.
**Survives costs?** the gates (ADX, volume, rising histogram) are the right *shape* for cost control; honest read: worth a test on XAUUSD/NAS100 M5.
**Next step:** re-implement on our M5, move fills to next-bar open, charge full round trip, compare to the same rules with no gates (isolate the gate value).

## 9 · STRATEGY · MACD + Volume-oscillator, XAUUSD M15
**Rules:** XAUUSD 15m momentum: MACD line/signal crossover confirmed by a volume-based oscillator for "strong trend shifts"; dynamic position sizing, structured entry/exit (exact thresholds in the source).
**Source:** PineIndicators, https://in.tradingview.com/script/k2ynWI6q-MACD-Volume-Strategy-for-XAUUSD-15m-PineIndicators/ (524 likes)
**Evidence:** none read — description only.
**Critique:** MACD has never been tested here — that is the point — but volume on our CFD feed is *tick* volume (known.md: "CFD tick volume is not exchange volume"); any volume gate is suspect on XAUUSD CFDs.
**Survives costs?** unknown; M15 momentum on gold typically pays spread only if the move is ≥ several dollars.
**Next step:** read the source for thresholds; test with volume gate ON vs OFF (volume may be noise on our feed).

## 10 · STRATEGY · Heikin Ashi Wick Momentum — momentum-decay exits, no indicators
**Rules:** reconstruct Heikin-Ashi from raw OHLC; enter when trend is strong "but not euphoric" (HA bodies directional, small opposing wick); exit when trend stops probing (growing opposing wick / shrinking body) — i.e. exit on momentum decay, not on a price level. No stop loss, no indicators; optional EMA21 / 50-200 SMA regime filter.
**Source:** TrendRiderPro, open-source, https://www.tradingview.com/script/NWUYjOxI-Heikin-Ashi-Wick-Strategy (12.9k uses)
**Evidence:** none published; author lists weaknesses: no stop loss, exits early in explosive trends, chops sideways, no volatility filter. Best claimed on D1 ETFs (QQQ/SPY/megacaps).
**Critique:** **HA closes are averages of OHLC, not tradable prices** — entries/exits on HA values are not fills you can get (mirrorpip doc: HA backtests are misleading). Signals must be computed on HA, filled on real bars.
**Survives costs?** unknown until re-run with real-bar fills; D1 hold = swap.
**Next step:** compute HA signals, fill on the next real bar's open, D1/W1 on NAS100 and XAUUSD; compare against a plain EMA-exit control.

## 11 · STRATEGY · Fracture Threshold Strategy [JOAT] — 3-layer gate, EMA4/5 trigger
**Rules:** three filters must all pass: (1) MasterTrend score = 7 EMA-alignment conditions, bull and bear scores 0–7, default minimum 5; (2) relative-volume regime gate = EMA(short MA volume / long MA volume) ≥ 0.90 (blocks entries when volume is >10% below average); (3) session filter — London 08:00–17:00 and NY 14:00–21:00 (timezone selectable), each toggleable. Trigger: EMA4 × EMA5 crossover on confirmed close. Stop 1.5×ATR(14), TP fixed at 3× stop distance, 2% equity per trade, no trailing.
**Source:** officialjackofalltrades, open-source Pine v6, https://www.tradingview.com/script/NwMwuyA5-Fracture-Threshold-Strategy-JOAT (2k uses)
**Evidence:** no period/trade count/WR published in what we read; defaults documented in detail.
**Critique:** 3:1 fixed RR with a 5-of-7 trend gate = low win rate expected (need >26% after costs to break even); session gate overlaps the known "session edges" that partially failed — but here it is a *filter on a trend system*, not the edge itself.
**Survives costs?** the ATR stop and volume gate are cost-aware design; honest read: testable as-is.
**Next step:** port to our symbols M15/M30, next-bar-open fills, full costs; ablate the three gates one at a time.

## 12 · FORMATION · RSI divergence fade on XAUUSD M5 (the non-sweep half of "Gold Sniper")
**Rules:** XAUUSD 5m: RSI divergence (price makes a new extreme, RSI does not) → fade; ATR-based stop; 1.5:1 reward target; session filter 08:00–20:00 UTC; max 10 trades/day; optional confluence with the liquidity-sweep engine.
**Source:** bobd01003 "Gold Prime / Gold Sniper", open-source, https://www.tradingview.com/script/hOQRDd8y-Gold-Prime
**Evidence:** built-in Strategy Tester, but no period/WR/PF published in the description.
**Critique:** **the sweep engine in the same script is the failed family** (pdh_sweep_reversal, ny_sweep_london_range_reversal, mechanical sweep-fade — all rejected/seen). Only the RSI-divergence leg is new here; divergence rules are usually drawn in hindsight unless the pivot is confirmed.
**Survives costs?** M5 fade on gold with 1.5:1 — borderline; spread is a large fraction of a 5m target.
**Next step:** extract only the RSI-divergence leg with confirmed pivots; test it separately from the sweep leg.

## 13 · STRATEGY · XAUUSD Scalping AGRESIV (EMA5/13 + RSI7 + ATR multiples, M1/M3)
**Rules:** M1/M3 XAUUSD: long/short on EMA5 × EMA13 cross, confirmed by RSI(7); SL and TP set as multiples of ATR (trailing stop added); minimum-ATR filter blocks low-volatility periods; best claimed London/NY.
**Source:** Andra2525, open-source, https://www.tradingview.com/script/5q4PsY3a-XAUUSD-Scalping-AGRESIV (1.3k uses)
**Evidence:** none published — author warns of "large number of trades and significant drawdowns", says it needs low spread.
**Critique:** M1 cross systems on gold are the classic case where spread+slippage exceed the target; no numbers = treat as a hypothesis.
**Survives costs?** probably not as published; the ATR floor is the only part worth salvaging (same idea as the gold-pro-scalper cost gate already recorded).
**Next step:** only test if the ATR floor is combined with a much larger target; otherwise skip as a near-duplicate of known cost-gate work.

## 14 · STRATEGY · Golden Vector Trend Orchestrator (GVTO) — H4/D1 multi-factor confluence
**Rules:** XAUUSD H4/D1 trend following: require alignment of three factors — trend structure, momentum, volatility — specifically to filter sideways whipsaws; entries/exits in the source (exact indicators not stated in the description).
**Source:** Gustav_Rex, https://in.tradingview.com/script/dxhgQwyI/ (812 likes)
**Evidence:** none published.
**Critique:** description gives no rules — "multi-factor confluence" without numbers is the usual vague pattern; supertrend/ADX-style trend filters already failed here (supertrend_adx −0.06R/tr).
**Survives costs?** unknown; H4/D1 holds pay swap.
**Next step:** open-source check first: if the three factors are just ADX+ATR+MA, skip it as the failed family again.

## 15 · STRATEGY · geraked/tradingview — 9 Pine strategies with WR/PF tables (EURUSD, USDJPY, EURJPY)
**Rules:** repo implements 9 named systems in Pine for TradingView backtesting; the two closest to our book: **BBRSI** (Bollinger + RSI, EURUSD M5) and **NWERSIASF** (USDJPY M15). Full table in README: CEZLSMA 70.2%/PF 5.39/457 trades EURJPY M1; 3MAF 76.7%/1.40 EURUSD M30; CP1 78.2%/1.48 EURJPY M1; BBRSI 75.0%/2.12 EURUSD M5; ABSAR 64.5%/2.00; DHLAOS 69.5%/3.10; MLCEL_MACD 51.0%/2.10; NWERSIASF 50.5%/1.33 USDJPY M15; LRCUTB 70.6%/1.60 USDCHF M15.
**Source:** https://github.com/geraked/tradingview — MIT licence.
**Evidence:** per-strategy WR/PF/trades/symbol/timeframe/date range + a demo video each. **But the windows are tiny**: CEZLSMA/CP1 cover 2023-07-02→07-12 (10 days), BBRSI 2023-06-18→07-14 (~1 month, 88 trades). Costs: unknown from the README.
**Critique:** 10-day test windows make the headline WRs meaningless (multiple-testing + regime luck); read the source and the Pine `commission`/`slippage` inputs before quoting any of them.
**Survives costs?** unknown — but the repo is cheap to mine (MIT, plain Pine, no auth).
**Next step:** open `strategies/` for BBRSI and NWERSIASF, extract defaults, re-run on our data with full costs.

## 16 · STRATEGY · RSI(14) 30/70 cross-back mean reversion with EMA100 filter (H4 EURUSD) — near the failed RSI family
**Rules:** H4 EURUSD: long when RSI(14) < 30 then crosses back above 30, price above EMA100 (short mirror: >70 then back below, price below EMA100); stop at recent swing high/low capped at 40 pips; target = EMA21 touch.
**Source:** https://github.com/LePotoRico2105/pine-script-strategies — MIT, Pine v5, Backtrex, `close[1]` anti-repaint.
**Evidence:** 2016–2026 M1 data, 312 trades, WR 58.1%, PF 1.41, max DD 9.8%, Sharpe 1.28; optimised 2016–2022, validated 2023–2026; 2-pip spread applied, no fill on exact limit. Costs: spread only (no commission/swap stated).
**Critique:** **near-duplicate of the failed `rsi2_oversold_uptrend`** — differs by RSI period (14 vs 2), H4 vs intraday, cross-back trigger and EMA100 regime filter, and it carries an OOS split the failed one didn't; still, it is the same reversion-in-trend idea that already came out +0.02 ATR with CI top +0.06.
**Survives costs?** doubtful on FX majors (H4 target = EMA21 touch is small vs our round trip); likely a NOT-TO-TRADE unless it transfers to XAUUSD.
**Next step:** replicate exactly on our data first as a *falsification* test — if it also fails, that strengthens the RSI-family rejection.

## 17 · STRATEGY · EMA21/50 crossover with daily-EMA200 regime filter (H1 FX)
**Rules:** H1: long on EMA21×EMA50 cross above, only when price is above the daily EMA200 (short mirror); stop 1.5×ATR(14), TP 3×ATR (1:2); `close[1]` signals, 2-pip spread.
**Source:** same repo — https://github.com/LePotoRico2105/pine-script-strategies (`ema_crossover.pine`), MIT.
**Evidence:** EURUSD+GBPUSD H1, 2016–2026: 847 trades, WR 52.3%, PF 1.34, max DD 14.2%, Sharpe 1.12; OOS 2023–2026 after 2016–2022 optimisation; ≥300-trade sample rule.
**Critique:** plain MA cross on FX H1 with a 1:2 ATR bracket — thin edge; spread-only cost model (no commission/swap); no placebo/benchmark comparison.
**Survives costs?** PF 1.34 with a 2-pip spread leaves little room for commission + swap on our CFDs; XAUUSD/NAS100 more promising than EURUSD if any.
**Next step:** test on our 7 symbols with full costs; if PF collapses below ~1.15, drop the family.

## 18 · STRATEGY · Dual Thrust (Chalek) — open-price ± K× range breakout, flat by session end
**Rules:** Range = max(HH−LC, HC−LL) over prior N days (default N=4–5). Upper trigger = session Open + K1×Range; lower = Open − K2×Range (K1, K2 may differ, e.g. 0.5/0.5 or 0.67/0.62). Close above upper → long; below lower → short; exit all at end of session (no stop in the base form).
**Source:** QuantConnect tutorial (github.com/QuantConnect/Tutorials, Dual Thrust); impls: je-suis-tm/quant-trading `Dual Thrust backtest.py`, letianzj/QuantResearch `backtest/dual_thrust.py`, letianzj/quanttrader example, fmz.com Pine version.
**Evidence:** **QuantConnect: SPY 2004–2017, Sharpe −0.37, drawdown 65.7%** (fixed K1/K2, basic version); letianzj: "Similar to quantconnect, got negative Sharpe −0.377"; lunefi blog claims "52% WR, 2.1 PF on forex" with no source. je-suis-tm's version is built around the London session (3am–12pm EST).
**Critique:** the only *reproducible* evidence we found is negative; the positive claim is an unsourced blog number; also it is structurally an ORB/London-breakout cousin (je-suis-tm says so itself) — families that failed.
**Survives costs?** unlikely in its published form; still worth one cheap run because our symbols are more trending than SPY-on-open.
**Next step:** one test, XAUUSD/NAS100, session-open triggers, flat by session end, full costs — then archive either way.

## 19 · RULE · Williams VIX Fix — synthetic fear index from price (no VIX feed needed)
**Rules:** compute a synthetic VIX from the symbol itself: highest(close, N) − lowest in the lookback, normalised into a 0–100 oscillator (the "Vix Fix"); deep readings = capitulation; buy when the synthetic index spikes to an extreme and then rolls over. Works on any symbol, so it does not need a VIX data feed.
**Source:** `Williams Vix Fix` strategy in https://github.com/Alorse/pinescript-strategies (`/strategies/`, v4); original concept Larry Williams.
**Evidence:** none read from the repo yet (README lists it, no numbers).
**Critique:** our known.md lead "VIX z-score spike → NAS100 mean reversion" was *untestable* (needs VIX); this is the price-only version, so it is genuinely new — but the underlying claim (fear spike → bounce) is the same claim, untested.
**Survives costs?** a signal frequency question, not a cost question — signals are rare, holds short.
**Next step:** read the repo file for exact N and thresholds; test on NAS100 and XAUUSD as a standalone formation with a placebo on shuffled spikes.

## 20 · STRATEGY · Keltner Channel trend-following (EMA/SMA ribbon + DM filter)
**Rules:** trend state = EMA(46) vs SMA(46); enter long when close breaks above the upper Keltner band (SMA(81) ± 2.5× average true range) *and* the ribbon says up *and* DM+>DM−; exit when close falls back below the lower band or the ATR/percent stop hits; backtest window inputs included; **commission 0.07% modelled in the script**.
**Source:** Wunderbit, `Keltner Channel - Trend Based Strategy.pine` in https://github.com/hasnocool/tradingview-pine-scripts (also a copy of HPotter's Camarilla backtest in the same repo).
**Evidence:** ETH/USDT 1h defaults; no WR/PF read. Costs: 0.07% commission in the declaration (present, at least).
**Critique:** shares DNA with the failed `bb_keltner_squeeze_release`/`squeeze_breakout` — but this is a *trend-following channel break with a ribbon filter*, not a squeeze-release; still, band-break systems have failed here before (squeeze_breakout −0.08R/tr).
**Survives costs?** band targets are wide → cost share low; expectancy will hinge on the ribbon filter.
**Next step:** test on NAS100/XAUUSD H1 with full costs, and ablate the ribbon (is the filter the edge or the band?).

## 21 · STRATEGY · DMI Toolbox — directional-movement trend system (3H crypto, 5y)
**Rules:** trend-following on the Directional Movement system: enter in the direction of the DMI/+DI−DI crossover when ADX confirms above a strength threshold (25+), exit on opposite signal; the "toolbox" adds regime/dashboard handling. Exact inputs are in the script (not read).
**Source:** quoted in thinkmarkets "Best community TradingView strategies 2026" (page body did not load; quoted via lunefi.com/blog/top-tradingview-pine-script-strategies-2026-backtests-win-rates-v6).
**Evidence:** **64% WR, PF 3.34, 2,985% net over 5 years on 3-hour crypto**; no OOS split, no trade count; lunefi warns v6 migration dropped such strategies by 15–25% PF and that a "64% WR may dip to 58% post-v6".
**Critique:** **near-duplicate of the failed `supertrend_adx` (−0.06R/tr)** — same ADX-confirmed trend family; 3H crypto ≠ our intraday CFD book; 2,985% is a curve-fit-smelling number with no benchmark.
**Survives costs?** low prior — bring only as a falsification test if the DMI+ADX gate differs materially from supertrend_adx.
**Next step:** skip unless the source shows a gate our supertrend_adx didn't have; otherwise log as "family already failed".

## 22 · RULE/FORMATION · Contextual gap study — gap behaviour conditioned on trend alignment and relative volume
**Rules:** for every gap (prior close → open), classify: trend alignment (price vs SMA) and volume expansion (relative volume / RVOL); then report sample size, hit rate of fill-vs-continuation, average return and profit-factor asymmetry *per bucket*, computed on the symbol's own history.
**Source:** SadashiTrading "Gap Analyzer", TradingView (in.tradingview.com/scripts/profitfactor listing).
**Evidence:** the script computes the stats live; no published numbers we could read. Its own stated limits: open-to-close only, no stops/TPs, no slippage — "directional context bias, not live execution PnL".
**Critique:** **adjacent to leads already in known.md** (nas100_opening_gap_fill being tested; "FX weekend gap fill", "fade CME weekend gaps" seen) — the new part is the *conditioning* on trend + RVOL, which those didn't do. CFD feeds often have no pre-open data → gap detection must use our daily bars' close vs next open.
**Survives costs?** a conditioning rule is free; the underlying gap trade may not be.
**Next step:** compute the same buckets ourselves on NAS100/XAUUSD daily bars (no need for their script) and see whether trend+RVOL actually separates fill vs continuation.

## Good places for future searches
- https://in.tradingview.com/scripts/xauusd/?script_type=strategies — TradingView strategy listing, no block, sorted "most popular"; richest single page found.
- https://www.tradingview.com/scripts/strategies/ — the general strategy listing (page 1 is mostly libraries; filter by open-source + market tag instead).
- https://www.tradingview.com/scripts/camarilla · /scripts/cpr — pivot-family listings; CPR/Camarilla are untested here.
- https://github.com/geraked/tradingview — MIT, 9 Pine strategies with WR/PF tables and short date ranges (read the windows!).
- https://github.com/LePotoRico2105/pine-script-strategies — MIT, 10y M1 backtests with an explicit OOS split and 2-pip spread; rare discipline for this genre.
- https://github.com/hasnocool/tradingview-pine-scripts — a box of Pine strategies incl. Camarilla backtest, Keltner trend (commission modelled), HA/Kaufman.
- https://github.com/Alorse/pinescript-strategies — 50+ strategies incl. Williams Vix Fix, DMI Winner, Double RSI, QQE; committed OHLCV snapshot + PineTS validation harness.
- https://lunefi.com/blog/top-tradingview-pine-script-strategies-2026-backtests-win-rates-v6 — aggregates community WR/PF claims and, usefully, the v5→v6 PF degradation warning.
- https://www.quantconnect.com/tutorials/strategy-library/dual-thrust — canonical Dual Thrust rules + a published negative result (Sharpe −0.37) — a rare honest baseline.
- Blocked/empty: thinkmarkets.com strategy article (JS shell, no body) — its content is reachable only via the lunefi quotation.

## Duplicates checked
Every item above was checked against `TradeLab/knowledge/failed.md` before searching and against `known.md` + `results/repo-trading-platforms-scan.md` before writing. Items 16 and 21 are flagged as near-duplicates of already-failed families (RSI-in-trend, ADX/supertrend) and included **only** as falsification tests; nothing else here duplicates a failed line, the current test book, or the previous scan's 12 items. Excluded as duplicates: plain ORB and its variants, London/Asian-range breakouts (incl. "London SR Cleaner"), VWAP-breakout-retest, generic VWAP/Bollinger mean reversion, EMA-pullback-into-cluster, liquidity-sweep engines, SMC/FVG entries, gold-Friday drift (known lead), inside-bar/engulfing/pin confirmations.
