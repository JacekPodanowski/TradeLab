# slow-fx-carry-trend-gold-swing-rules
Searched: Quantpedia (FX carry, dollar carry), QuantConnect (carry reproduction), MQL5 code base (gold H4 breakout EA), Oxford Strat (weekly ORB), Moon The Train (gold H4 SuperTrend lab), Pineify (silver EA, full .mq5 source), Vendors (MQL5 market, cTrader). Result: 5 items. Blocked: quantifiedstrategies.com (bot gate "Verifying you are not a robot" — rules taken from search snippet, numbers unknown).

## 1 · STRATEGY · Gold H4: Donchian-20 breakout, 200-EMA filter, 2R target — full net-of-cost numbers
**Rules:** XAUUSD H4, long only. On the close of an H4 bar: if close > highest high of the previous 20 H4 bars (fresh — previous bar did NOT close above it) AND close > 200 EMA, buy at market. Stop = 2 × ATR(20) from the real fill; target = 2R (fixed, not a trail). One position, no pyramiding, 1% risk, skip if spread > 10% of stop distance (we have no spread filter — note below). No shorts by default; sells tested separately and lost. Free public EA (`GoldBreakoutEA.mq5`), inputs: InpEntryBars 20, InpATRPeriod 20, InpStopATR 2.0, InpUseTrend true, InpTrendEMA 200, InpAllowLong true, InpAllowShort false, InpExitMode "Fixed target", InpTargetR 2.0.
**Source:** Ali Akbar (RanaAli878), MQL5 CodeBase 77691, https://www.mql5.com/en/code/77691 (free; read the actual EA page; source file downloadable).
**Evidence:** XAUUSD H4, 2020-01-01→2026-09-20, MetaQuotes-Demo, "every tick generated from M1, random delay", 10,000 USD, 1% risk. **Costs: spread and swap included**, commission 0 (their server); swap paid −472.01 total. 198 trades (all buys), win 46.97%, PF 1.77, net +9,029.72, max equity DD 11.38%, Sharpe 2.25, avg hold ≈71 h, largest loss −174.89, max 9 losses in a row (−889.86). By year: 2020 +5.1%, 2021 −2.9%, 2022 +4.6%, 2023 +4.8%, 2024 +24.0%, 2025 +27.1%, 2026 +7.9% — 6/7 years up; 2024–25 gold rally is most of the money (author admits it). Exit variants tested: 3-ATR trail +2,554; 10-bar Turtle channel +3,393; fixed 2R target +4,579 (winner); adding the 200-EMA filter to it +4,777, worst-year DD 13.98%→10.21%. Buys+sells: +5,231 (310 tr, PF 1.28); the 116 sells lost −2,080. No OOS split shown (their year-by-year is the honesty check). EURUSD H1 "not built for forex": PF 1.03.
**Critique:** Long-only through a historic gold bull; 2021 was a losing year; no true holdout; one broker's data; no commission in the sim (we charge 0.07); no gap-aware stop model; first commenter calls it "classical curve fitting of the gold bull run". The 200 EMA filter and the 2R target are the parts that differ from our dead Donchian lines.
**Survives costs?** Yes, on arithmetic: our round trip on XAUUSD = 0.15+0.07+0.1 ≈ 0.32 vs a 2-ATR(20) H4 stop ≈ 60–120 → 0.3–0.5% of stop; swap −0.45/night on ~71 h holds ≈ 1/night/trade, which their test already paid and showed as −472 total. This is the only gold-swing source watched with swap modelled.
**Next step:** Re-test on our 10y M1->H4; require it to beat its year-by-year *and* sit above the random-entry placebo (see item 3); force the same-bar SL/TP-to-loss convention. Notes for the engine: no per-trade spread filter → add as a filter flag or test without.
**This revisits failed:** `donchian20_breakout_continuation` and strategy `donchian_trend`. New vs died lines: H4 not M30/H1, a **fixed 2R target** instead of a measured-move/chandelier trail, a **200-EMA trend gate**, and these numbers are **net of swap** (the failed repo tests were mostly gross). If it only survives because gold bulled, the year-by-year will show it.

```yaml
# strategies/xauusd_h4_donchian/v1.tsf.yaml
tsf: "1.0"
meta:
  id: xauusd_h4_donchian
  version: 1
  name: Gold H4 Donchian-20 breakout, 200-EMA filter, 2R target
  author: RanaAli878 (MQL5 77691); drafted from source
  created: 2026-10-07
  scope: {type: general}
  description: >
    [long only] XAUUSD H4. Buy when an H4 bar closes above the highest high of the previous
    20 H4 bars and close > 200 EMA. Stop 2 x ATR(20) from fill, target 2R, one position.
    Source: https://www.mql5.com/en/code/77691
  tags: [trend, breakout, gold]
  lineage: {parent: null, origin: source, changes: []}
market:
  symbols: [XAUUSD]
  timeframes: [H4]
  context_timeframes: [D1]
session:
  timezone: UTC
  days: [mon, tue, wed, thu, fri]
  entry_windows: [["00:00", "23:59"]]
  flatten: {before_weekend: false}
params:
  channel: 20
  atr_len: 20
  ema_len: 200
  sl_atr: 2.0
  target_r: 2.0
indicators:
  atr:  {fn: atr, length: $atr_len}
  dc:   {fn: donchian, length: $channel}
  ema:  {fn: ema, length: $ema_len}
filters:
  - {name: above_trend_ema, when: close > ema[1]}
open:
  long: {trigger: "cross_above(close, dc.upper[1])", order: {type: market}}
  max_per_day: 1
  one_position: true
close:
  stop_loss: {atr: $sl_atr}
  take_profit: {r: $target_r}
risk:
  size: default
```

## 2 · STRATEGY · Silver H1: EMA20/100 cross + ATR-expansion gate, 1.8-ATR stop, 2.2-ATR trail
**Rules:** XAGUSD H1. Long: EMA20 crosses above EMA100 and the close is above both; short: the mirror. Gate: ATR(14) above its own 50-period SMA (expansion, not mid-range chop), and ATR ≥ 0.35 USD. Target session London–NY overlap 07:00–17:00 GMT. Stop 1.8 × ATR(14); trail 2.2 × ATR once price is +1.5% in profit; close instantly on the opposite EMA cross; one position, 120-min cooldown after the last close. Full .mq5 source published (all inputs verbatim).
**Source:** Pineify, "Silver XAGUSD Expert Advisor", https://pineify.app/mql5/silver-xagusd-expert-advisor (opened; code read).
**Evidence:** Vendor backtest 2021–2025, XAGUSD H1: win 54.7%, max DD 18.2%, Sharpe 1.18. No trade count, no cost value (likely default = low). No OOS split stated.
**Critique:** Vendor; claims costs realistic but doesn't show the number; the code text claims a session gate the shown snippet doesn't enforce (verify before coding); the +1.5% trail activation is not on the stop grid (≈ 0.5R here). Silver, not gold — under-tested in our book.
**Survives costs?** Likely: our XAGUSD round trip = 0.025+0.0014+0.015 ≈ 0.0414 vs a 1.8-ATR(14) H1 stop (ATR gate ≥ 0.35 → stop ≥ 0.63) ≈ 6.6% of stop. Swap: short XAGUSD is FREE on our table (long −0.008/night), so the short leg costs nothing to hold.
**Next step:** Test as-is on 10y M1; run with and without the 07:00–17:00 gate; report the gate's contribution (single factor at a time).
**Engine gaps:** no SMA-of-ATR indicator (substitute: ATR rising N bars or atr > k×stdev); no counter-cross as an exit type (test the trailing-only version first; a close-on-cross needs new code).

```yaml
# strategies/xagusd_h1_ema_cross/v1.tsf.yaml
tsf: "1.0"
meta:
  id: xagusd_h1_ema_cross
  version: 1
  name: Silver H1 EMA20/100 cross with ATR-expansion gate and ATR trail
  author: Pineify (pineify.app); drafted from published .mq5
  created: 2026-10-07
  scope: {type: general}
  description: >
    XAGUSD H1, both sides. EMA20/EMA100 cross with close on the winning side, ATR(14) expansion
    gate, stop 1.8 ATR, 2.2-ATR trail active only after ~0.5R profit, London-NY session.
    Source: https://pineify.app/mql5/silver-xagusd-expert-advisor
  tags: [trend, silver, cross]
  lineage: {parent: null, origin: source, changes: []}
market:
  symbols: [XAGUSD]
  timeframes: [H1]
  context_timeframes: [H4]
session:
  timezone: UTC
  days: [mon, tue, wed, thu, fri]
  entry_windows: [["07:00", "17:00"]]
  flatten: {before_weekend: false}
params:
  fast: 20
  slow: 100
  atr_len: 14
  sl_atr: 1.8
  trail_atr: 2.2
  activate_r: 0.5
  min_atr: 0.35
indicators:
  ema_fast: {fn: ema, length: $fast}
  ema_slow: {fn: ema, length: $slow}
  atr:      {fn: atr, length: $atr_len}
filters:
  - {name: atr_floor, when: atr.value > $min_atr}
open:
  long:  {trigger: "cross_above(ema_fast.value, ema_slow.value) and close > ema_fast.value and close > ema_slow.value", order: {type: market}}
  short: {trigger: "cross_below(ema_fast.value, ema_slow.value) and close < ema_fast.value and close < ema_slow.value", order: {type: market}}
  one_position: true
close:
  stop_loss: {atr: $sl_atr}
  trailing:  {type: atr, mult: $trail_atr, activate_r: $activate_r}
risk:
  size: default
```

## 3 · LEAD + RULE · Gold H4 SuperTrend plus trade management: exits are where the edge is; and the H4-open-hour robustness gate
**Rules:** Base signal = KivancOzbilgic's public TradingView "SuperTrend STRATEGY" (gold H4). The author's contribution is a private trade-management + risk-sizing layer that closes early instead of riding to the SuperTrend flip: avg hold 9.1 d → 1.2 d. Exact management rules NOT published ("not publishing the exact rules yet"). What is public is how it survives.
**Source:** truongxx, Moon The Train, https://moonthetrain.com/lab/supertrend-strategy-optimization-gold (opened).
**Evidence:** XAUUSD H4, 29 Jan 2020–16 Sep 2026, Exness ticks, **spread + commission included, swap excluded**. Same 267 entries. Original: PF 1.97, worst-period PF 1.02, worst year 0.77 (2 losing years: 2021, 2022), +3,997 USD/0.01 lot, win 43.4%, max DD 658. Managed: PF 1.97, worst-period PF 1.65, worst year 1.59, 0 losing years, +1,359 USD/0.01 lot, win 52.8%, max DD 173. The traps they found: (a) random entries at the same frequency + same management → median PF 0.96 (management is not the edge; the entries carry it); (b) **shifting the H4 candle-open hour (00:00→03:00 UTC) collapsed the first optimized version (worst-period PF 1.59→0.74–0.96) though walk-forward and placebo had passed**; the final version holds at 1.22–1.38 across all four candle hours; (c) 35 neighbour settings all ≥ 1.06 worst-period; OOS 2024–2026 PF 2.01.
**Critique:** No swap modeled (they note it; avg hold fell so swap drag is smaller), one 6.7-yr gold-bull window, single instrument, closed rules → repro will not match exactly; SuperTrend is already a tested family for us (supertrend_adx archived, supertrend_ema200_trend live).
**Survives costs?** Managed version, unproven until rules are public; the honest residue is the two RULES below, which cost nothing.
**Next step:** (1) RULE to adopt: any H4 strategy we ship must be re-run at H4 open hours 00:00/01:00/02:00/03:00 UTC and only accepted if the worst-hour result is > break-even (a ~6-year H4 result that dies at one hour is a ceiling artefact, not an edge — worth the exact +599,885 lesson from the NQ audit, but on the candle grid instead of the calendar). (2) Re-test the base KivancOzbilgic gold H4 SuperTrend entries with our own short-hold exit variants (1R/2R target, time stop) to reproduce the "entries carry the edge" claim; pair with the placebo check.

## 4 · NOT-TO-TRADE · Weekly opening-range breakout: dies with realistic costs on 42 futures since 1990
**Rules:** Weekly bars. Long stop at [weekly open + Stretch], short stop at [weekly open − Stretch]; Stretch = SMA over Stretch_Length weeks of Noise, where Noise = min(High−Open, Open−Low) of the weekly bar, × Stretch_Multiple (1.0–4.0). Exit: stop-loss at 6 × ATR(20). 1% fixed-fractional risk. This is the canonical "weekly range break" the topic asks about.
**Source:** Oxford Strat R&D, "Opening Range Breakout – Weekly Bars", https://oxfordstrat.com/trading-strategies/opening-range-breakout-weekly/ (opened). MATLAB; full grid over Stretch_Length [1,40] × Stretch_Multiple [1.0,4.0]; 42 US futures, 34 years, 1980/01/01–2014/01/31.
**Evidence:** With no costs the strategy holds (their Figure 1). With a **$100 round-turn commission+slippage** it dies: "Since 1990, the trading strategy stopped working once the realistic cost of trading is applied." Rated D.
**Critique:** 42-futures average hides the metals; $100 RT is generous for futures but the point stands — the same range-break family that our ORB/Donchian tests already killed. Corroborating, from this pass: validatedstrategies.com/strategy/orb-xauusd retired gold NY 30-min ORB on 2/11 gates (PF 0.934 vs placebo p95 0.950, 2017–2026, 2,390 trades, costs/slippage in sim) — the ORB family on gold carries no direction.
**Survives costs?** No — its own conclusion is that costs kill it.
**Next step:** None as a live strategy. Use it, plus our archived `pwh_pwl_sweep_reversal`/ORB rows, to refuse "weekly range break" proposals unless a source shows a net-of-cost metals result.
**This revisits failed:** ORB family (`us_open_orb`, `nas100_orb_breakout`, `xtiusd_pit_orb`) and the Donchian/range-break rows — this item is external confirmation, not a revival.

## 5 · RULE + LEAD · FX carry on our book: the tradable residue is "trend + the free-swap side", not carry alone
**Rules (not a single strategy; the testable claim):** (a) the G10 carry edge is a cross-sectional portfolio (long top-3 high-yield, short top-3 low-yield, monthly rebalance) — needs a 10–20-currency universe and an interest-rate feed: NOT expressible in our engine, and our 10y prices cannot reproduce it. (b) What IS on our book is the swap: only four FX/metals sides cost us nothing to hold overnight — **short EURUSD (0), long USDJPY (0), long USDCAD (0), short XAUUSD (0), short XAGUSD (0)**; every other side bleeds the longer it is held (long XAUUSD −0.45/night, short USDJPY −0.012/night). So a "carry" overlay = run slow trend signals and take only the free-swap side; holding the funded side for weeks is the unstated swap cost most FX carry backtests omit.
**Source:** Quantpedia "FX Carry Trade" https://quantpedia.com/strategies/fx-carry-trade (opened; DB Currency Carry USD index 7.27%/yr 1989–2009; rules: long 3 highest-rate, short 3 lowest, monthly); QuantConnect reproduction of Quantpedia "Dollar Carry" (opened) → net −2.9%, Sharpe −0.367 over its window (the recent-term carry is flat); Quantpedia "Improving FX Carry with Exotics/Frontier Markets" (Török 2023): the post-GFC carry premium survives only if the universe expands to frontier/pegged currencies (NDFs), i.e. the developed-market carry we could trade has decayed; "Three Insights..." (opened): the best carry rule rarely repeats into the next sub-period. quantifiedstrategies.com carry-trade-strategy (blocked; from snippet): USDJPY carry (lend US 10y, borrow JPY 10y, monthly) was flat alone and only "made profits" with the filter DXY > its 10-month SMA — that filter needs a DXY feed we do not have.
**Critique:** Carry + momentum are the two robust FX factors, but both are portfolio constructions in the literature; per-pair versions collapse onto plain trend, which we already test (tsmom_12m, fx_ema_cross_daily_trend are live). Nothing here claims a net positive single-pair FX carry.
**Survives costs?** The free-swap-side rule costs nothing and needs only our swap table. Pure G10 carry does not (swap + spread on weekly holds; the recent-term factor turned negative in the QC reproduction).
**Next step:** As a RULE/filter, tilt the existing slow FX/trend tests (tsmom_12m, fx_ema_cross_daily_trend) to the free-swap side only and compare; report the swap column separately so the cost is visible. Optionally flag "engine needs: a portfolio mode or an interest-rate feed" before any true cross-sectional carry test.

## Good places for future searches
- https://www.mql5.com/en/code : free EA CodeBase with real-tick, spread+swap-modelled XAUUSD H4 backtests — cheapest honest gold-swing numbers found this pass (this topic's 77691; also 77686/77687 Turtle/gap tools).
- https://oxfordstrat.com/trading-strategies/ : open, rate-limited-friendly, publishes the honest negative (weekly ORB D-rating with costs) — rare.
- https://moonthetrain.com/lab/ : independent EA audits with placebo and candle-timing tests; rules private but the test methodology is reusable.
- https://pineify.app/mql5/ : full .mq5 source + vendor backtest claims for XAGUSD and other metals; treat numbers as marketing, rules as real.
- https://validatedstrategies.com : the 11-gate battery (incl. a real placebo) for retiring archetypes like gold ORB; cite as negative evidence.
- https://quantpedia.com : carries the FX carry/momentum portfolio blueprints and honest recent-term reproductions (incl. a negative QC result).

## TradeLab draft check

Python ran `tradelab validate` on each draft block (a formation as the Formationer compiles it). Valid = it compiles, not that it codes the item's claim: the Manager checks that (MANAGER.md task 4).

- `strategies/xauusd_h4_donchian/v1.tsf.yaml`: 1 error(s): ParserError: while parsing a flow mapping
  in "<unicode string>", line 35, column 5:
      - {name: above_trend_ema, when: cl ... 
        ^
expected ',' or '}', but got '['
  in "<unicode string>", line 35, column 46:
     ... ove_trend_ema, when: close > ema[1]}
                                         ^
- `strategies/xagusd_h1_ema_cross/v1.tsf.yaml`: 4 error(s): ERROR   E_SCHEMA [meta.lineage.origin]: meta.lineage.origin must be one of human, lab, fork, specialize, invert; ERROR   E_SCOPE [meta.description]: the description must start with [GENERAL] Works on: ...; ERROR   E_HOLD_FOREVER [session]: set flatten.at, max_hold or flatten.before_weekend so nothing is held forever

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `xauusd_h4_donchian` (strategy): Imported: `strategies/xauusd_h4_donchian/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `xagusd_h1_ema_cross` (strategy): Imported: `strategies/xagusd_h1_ema_cross/v1.tsf.yaml`, untested; the Lab tests it by itself
