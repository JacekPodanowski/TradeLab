# Git repo scan — public auto-trading repos, what is actually reusable

**Date:** 2026-10-05 · **Method:** GitHub REST API (unauthenticated), ~20 repo searches + full source reads of the
strongest candidates. **Blocked:** nothing — `api.github.com` and `raw.githubusercontent.com` answered every
request with plain `curl`, no headers, no TLS impersonation, no retries. That is the single most useful
operational fact of this round: **GitHub is the cheap surface.** No Reddit-style rationing needed.

---

## 1 · The biggest win is not a strategy, it is the simulation-convention audit

**[giovannibrusco/nq-intraday-breakout](https://github.com/giovannibrusco/nq-intraday-breakout)** — NQ ORB,
2015-03→2025-04, 3.4M M1 bars → 693,117 M5, 1,728–1,736 trades, cost $20.00/contract/round-turn.
Sharpe 0.95 (as published) → 1.11 (corrected) → 1.02 (corrected + pessimistic fill). CAGR ~15.7%.

The repo exists to answer "which backtest conventions are load-bearing?", and it publishes the PnL delta of
each one. **Eleven corrections together were worth only +1.1%. A single one was worth −15.7%.**

| Convention | ΔPnL | Note |
|---|---:|---|
| Entry fill: bar close vs breakout level | **−$522,990** | the whole ballgame; unresolved, author reports it as a band |
| CME trading-day mapping (post-halt bars → next session) | **+$599,885** | shifts max-hold timing and per-day caps |
| Scan overnight bars, not just the session | **−$513,285** | +91 trades, all losers — session pre-filter hid overnight stop-outs |
| Cost model $9.20 → $20.00 RT | −$267,587 | missing slippage side is exactly $7.50/ct |
| Gap-aware fills (fill at open through a gap) | +$227,300 | sign is data-dependent — don't quote synthetic magnitudes |
| Max-hold exit at session close | +$141,815 | |
| Block entry on the window's last bar | −$77,905 | |
| Exclusive window end | −$73,815 | +33 trades |
| Drop calendar-day equity padding | 0 | but **+0.173 Sharpe** |

**The equity-padding finding is the one to steal today.** Padding a sparse equity curve to 365 calendar days
then annualising with 252 trading days deflates Sharpe by exactly **√(252/365) = 0.831**, i.e. it inflates the
*benchmark* by **1.205×**. In that repo the entire headline Sharpe improvement over its own QQQ benchmark was
this artefact, on a byte-identical price series. Control check: measured 1.2052 vs closed-form 1.2036, 0.13%.

**Adopt regardless of strategy:** signal on bar close → fill at **next bar's open** + slippage → re-base
target/stop to the real fill. Mark to market daily *including open positions*. Align any benchmark to *your*
equity dates. Run data diagnostics before trusting a metric: bars/day for coverage, feed timezone inferred from
the cash-open volume spike, roll-gap clustering (note: ~33% clustering in roll months is exactly chance, so
clustering is *absence of evidence*, not proof of back-adjustment).

## 2 · Second-biggest win: two honest validation frameworks to copy

**[sam-bateman/trading-orb](https://github.com/sam-bateman/trading-orb)** — 20 US equities, M5, 10y
2016–2026, 4,292 trades, +$30,989 on $100k, CAGR 2.71%, PF 1.31, Sharpe 2.47, maxDD 1.27%, WR 50.3%,
costs $0.03/share RT. Rules as coded: OR = 09:30–09:50 ET, entry 10:00–11:30 ET, `rel_volume ≥ 1.2` vs the
20-day rolling mean **at the same time of day**, target 0.75×OR, stop 0.50×OR, max 3 concurrent, $600
daily-loss halt, flatten 15:50 ET, next-bar-open fill. The **same-time-of-day relative-volume filter** is a
directly portable idea for our session entries.

Its real value is honesty as a template, plus a checkable threshold list: PF ≥ 1.2, Sharpe ≥ 1.0, Monte Carlo
> 80% of trials positive, both half-splits positive, ≥50% of tickers/months/years positive, survives 2× slippage,
not outlier-dependent, >3 issues = MARGINAL.

**But do not copy its statistics as a ceiling.** Verified absent by full-repo grep: multiple-testing
correction, deflated Sharpe, block bootstrap, placebo test, parameter-plateau check, purged/embargo CV. It
validates a config picked by max train-Sharpe across **864** configurations (it *claims* ~8,000) with a single
50/50 split whose boundary day sits in **both** sets. Its Sharpe is `mean/std·√252` with no risk-free term, and
its max drawdown is on the trade-by-trade `cumsum − cummax()`, not a daily equity grid. Its own README documents
the overfit arc honestly (41-day sample → Sharpe 4.02 → 7.19 → 8.27, collapsed OOS). Good discipline, weak gates.

**[jayadevrana/mt5-london-breakout-research-agent](https://github.com/jayadevrana/mt5-london-breakout-research-agent)**
— ⚠️ **carries an `AI-NOTICE` licence: USD 1,000/yr, and explicitly forbids AI ingestion. Do not copy its code or
reproduce its rules.** The *methodology* in `optimizer.py` is worth describing in our own words:

1. OOS profit factor ≥ 1.15
2. Walk-forward: profitable OOS windows / total ≥ **0.60** (6 windows, 70% in-sample)
3. Monte Carlo p95 max drawdown ≤ 0.20 (5,000 bootstrap resamples, seeded, ruin at −50%)
4. Cost-stress PF ≥ 1.05 under **+0.5 pip spread and +0.3 slippage**
5. Sample ≥ 200 trades — and the code actually tests ≥ 60, a labelled bug worth copying as a *habit* (assert the
   threshold you claim)
6. Fragility: `plateau_ok` if the top-5 configs span less than half the best score

Also: staged de-risking (DD 2/5/8/10% → risk 0.5/0.35/0.25/0.20/0%), step-up only after 3 profitable days or
25% DD recovered, and a live latch requiring three independent confirmations before any real order.

Its cost model is the correct shape and worth copying: `spread 0.7 + slippage 0.3` pips, **half charged at
entry** (`fill = next_open + cost/2`), remainder at exit. Real round trip. Its rules: EURUSD M15, Asia range
00:00–07:00, London 07:00–11:00, flat by 20:00, trigger = close beyond the Asia edge ± 0.10×ATR(14),
SL = min(1.10×ATR, distance to the opposite Asia side), TP = 1.60×SL, max 2 trades/day, reject spread > 1.2 pips.
**No results files at all** — no numbers to lean on. And sessions are **broker server time with no DST
handling**, which is a bug, not a simplification.

## 3 · Testable rules worth pulling out of the source

**[n30dyn4m1c/gold-pro-scalper](https://github.com/n30dyn4m1c/gold-pro-scalper)** — XAUUSD **M1** mean
reversion, the only repo found whose bars, symbol and timeframe match our book exactly. No published
performance, so it is a hypothesis, not a result. Two things in it are worth stealing:

- **The cost gate.** Trade only when the dispersion *and* the distance to target are clear multiples of the
  full round-trip cost: `StdDev ≥ 3× cost`, `TP distance ≥ 4× cost`. This is a cost-normalisation filter, and
  it generalises to every mean-reversion entry we have.
- **Once-per-bar decisions on closed-bar data**, server-side limit TP at the mean, retargeted each bar but
  floored so a fill still covers cost. `SL = max(800 pts, 2.5×ATR)`, time exit 40 bars, BE after 1×ATR.
  Entry: closed-bar Z beyond ±2.2, turn confirmation, ADX ≤ 22, ATR ratio 0.4–2.0× its 50-bar average,
  spread ≤ 50 pts, session 10:00–20:00, no high-impact USD news ±60 min.

⚠️ Its money management is 10% risk per trade on small accounts. We exclude that; take the signal and the cost
gate, keep our own sizing.

**[anas1412/orb-backtest-script](https://github.com/anas1412/orb-backtest-script)** — M1 XAUUSD, all-UTC logic:
Asia range = first 15 M1 bars from 00:00 UTC, trigger = first close outside the range within 14 min, market
entry at **next bar open**, SL = range midpoint (`sl_pct_of_range 0.5`), TP = 2.0R, force-close after 1h, 1
trade/day, same-bar SL+TP resolves as **SL first** (conservative — correct). **Its cost model is absent by
default** (`spread_pips = 0.0`, `slippage_pips = 0.0`, `_apply_costs` is a no-op) and it ships no results
files, so its numbers are unverified. Still worth reading for `data_loader.py:detect_utc_offset`, which
**infers the broker UTC offset from weekend gaps** (solves from the Sunday reopen, verifies the Friday close,
refuses on conflicting votes) — exactly the problem our Dukascopy/HistData feeds have.

**[JamesRPowell/LiquiditySweep](https://github.com/JamesRPowell/LiquiditySweep)** — the cleanest
rule-translation exercise found, and it is a genuinely testable formation. Sessions are fixed UTC (London
08:00–14:00, NY 14:00–18:00). Sequence: **NY trades below the prior London session low → watch state opens →
a 5-min close above a confirmed swing high (break of structure) → price retraces into the 50% equilibrium of
that leg or into a 3-candle fair value gap → long, exit at the prior London high.** Long-only, no stop.
On NQ/ES/YM/RTY/GC/EURUSD, 60 days of M5, **test-period Sharpe beat buy-and-hold on all six** (0.32/0.33/0.33/
0.26/0.13/0.57). It also A/B-tested an extra 1-min BOS confirmation: **mixed and asset-dependent** (NQ and RTY
better, ES/YM/GC worse) — so higher-timeframe confirmation is not automatically better.

Caveats that matter: only **60 days**, **no costs at all**, no stop, and the author flags that the four US
equity indices are correlated so it is three market types tested twice, not six independent confirmations.
Methodologically it is the best-behaved repo of the set: signals shifted one bar to kill look-ahead, an
explicit state machine, cross-timeframe merge done without leakage, and an honest note that a swing high on
the last bar of a session can never be confirmed.

**[ShiTmoZ/forex](https://github.com/ShiTmoZ/forex)** — Tokyo→London breakout + Judas swing, genuinely UTC,
15m, EURUSD/GBPUSD/JPY/AUDUSD/GC=F. Rules: Asia 00:00–06:00, London 07:00–12:00 UTC; Mode A needs a body
≥ 0.55 of range with a close beyond the Asia edge, SL = bar low − 2 pips, risk gate `4 ≤ risk ≤ 0.85×range`,
TP 2.0R; Mode B (Judas) sweeps 2–25 pips and closes back inside, SL = extreme + 1.5 pips, TP 2.0R.

**Its results are an artefact and should not seed a prior.** It reports 83% win rate and PF 28.7 because it
(a) enters at the signal bar's **close** rather than the next bar, (b) charges spread **once, one-sided, at
entry**, (c) models no commission and no swap, and (d) never computes max drawdown. A "win" books exactly the
R multiple with zero cost. Treat the rules as a hypothesis, the numbers as marketing.

**[francomascareloai/EA_SCALPER_XAUUSD](https://github.com/francomascareloai/EA_SCALPER_XAUUSD)** (248★) — I
read the docs, **not** the `.mq5` sources, so its coded rules are unknown. Its honest baseline is the useful
part: a plain MA 10/50 cross over 2020-2024 gave 9,915 trades, WR 31.41%, PF 0.97, Sharpe −0.48, maxDD 83.37%.
Its v2.2 headline — 1,530 trades, WR 87.1%, PF 7.57, **Sharpe 268.41** — is not credible. Its
`DATA_QUALITY_REPORT.md` is a good template: scored QC over 4 files, **0 passed**, 75/100, 13 gaps > 2.5 days,
17,177 bars priced outside $800–3500, 94.5% completeness. Its footprint/order-flow filter was **removed for
cause** (0 trades in walk-forward, Sharpe −13.35) — worth noting, since order-flow is on our exclusion list
anyway. Its Hurst regime filter and "confluence score ≥ 70" are opaque heuristics; its GATE_5 is an ML black box.

## 4 · Screened OUT — do not spend a read on these

The GitHub search for gold/XAUUSD is heavily polluted with AI-generated clone farms. Identical descriptions,
hundreds of stars, no substance:

- `triqbit/mt5-ai-xauusd-trader` (155★, **562 open issues**, "merged from 25+ top repos"), `zero-was-here/tradingbot`
  (200★), `3aLaee/xauusd-trading-bot` (182★), `codebytemirza/XAUUSD_TRADING_ASISTENT_AI` (143★),
  `GifariKemal/xaubot-ai` (87★) and `0xagarg/xau-ai-trading-bot` (56★) — the last two have **byte-identical
  descriptions**, which is the tell.
- **Unusable method:** `jayadevrana` (licence, above) · anything needing order flow / footprint / tick data ·
  grid and martingale EAs (our rules exclude them, and most of these are martingale in disguise).

Promising-looking but **not yet read** (candidates for the next pass):

- [validatedstrategies.com/strategy/ORB](https://validatedstrategies.com/strategy/ORB) — from search results,
  **I did not open it.** Claims a pre-registered 11-gate battery with a random-permutation placebo: gold NY ORB
  scored PF 0.934 against a placebo p95 of 0.950 on 670,927 Dukascopy M5 bars, 2017→2026, 2,390 sessions, and
  was **retired** — "the entry direction is random". If real, that is a **NOT-TO-TRADE** finding directly
  contradicting the ORB family we hold, plus a reusable gate framework. High priority to verify.
- [quantrocket-codeload/calspread](https://github.com/quantrocket-codeload/calspread) — intraday calendar-spread
  backtest using **1-minute bid/ask bars** from IB, Bollinger mean reversion, in Moonshot. Unread. Potentially
  the best live bid/ask cost model we can find.
- [LukeBurbank/Cpi-NQ-Reaction-Analysis](https://github.com/LukeBurbank/Cpi-NQ-Reaction-Analysis) — event study
  of CPI releases on NQ, 2022–2026. Unread.
- [Pikachunou/nq-quant-research](https://github.com/Pikachunou/nq-quant-research) — MNQ intraday lab. Read: it is
  an EMA baseline with **no results committed**. Low value beyond its stated roadmap.
- Validation/infra worth mining for code, none read yet:
  [eslazarev/purged-cross-validation](https://github.com/eslazarev/purged-cross-validation) (38★, sklearn-compatible
  purging/embargo/CPCV/deflated Sharpe),
  [quantskills/skill-backtest-overfit](https://github.com/quantskills/skill-backtest-overfit) (39★, DSR + PBO via
  CSCV + Harvey-Liu haircut),
  [Aliipou/backtest-audit](https://github.com/Aliipou/backtest-audit),
  [ITheClixs/crypto-return-predictability](https://github.com/ITheClixs/crypto-return-predictability) (stationary
  bootstrap, Clark-West, Holm/Benjamini-Hochberg FDR — the most statistically careful description of the set),
  [mchiuminatto/triple_barrier](https://github.com/mchiuminatto/triple_barrier),
  [dreyhsu/Meta_Labeling](https://github.com/dreyhsu/Meta_Labeling),
  [aurelien-gentile/crypto-meta-labeling-pipeline](https://github.com/aurelien-gentile/crypto-meta-labeling-pipeline)
  (LdP end-to-end: dollar bars, uniqueness weights, purged CV, bet sizing),
  [fracdiff/fracdiff](https://github.com/fracdiff/fracdiff) (339★, fractional differentiation),
  [nieledran/backtesting-engine](https://github.com/nieledran/backtesting-engine) (NautilusTrader-based, claims
  microstructure calibration).

## 5 · Concrete candidates for TradeLab, ranked

1. **Cost-normalised entry gate.** Only take a mean-reversion entry when the Z-extreme and the target distance
   are each ≥ 3–4× the modelled round-trip cost. Directly attacks the "cost over 20-25% of target" problem in
   our notes. Source: `gold-pro-scalper`. Testable on all 7 symbols in minutes.
2. **Re-derive every headline Sharpe on a non-padded daily equity grid**, and report the √(252/365) = 0.831
   correction wherever a previous result used calendar padding. Free, and it may have been flattering us.
3. **Fill-convention A/B on ORB**: close-of-breakout-bar vs next-bar-open vs gap-aware stop fill, one variable
   at a time, with the ΔPnL attributed per flag. The NQ audit says this is worth more than everything else combined.
4. **Same-time-of-day relative-volume gate** (≥ 1.2× the 20-day mean for that clock hour) on our session
   entries — from `trading-orb`.
5. **NY-sweeps-prior-London-low → M5 BOS → retrace to 50%/FVG → long, exit at prior London high**, on NAS100 and
   XAUUSD M5. A real, fully specified formation with a published (if short and cost-free) result. Needs costs
   and a proper sample added.
6. **Adopt the 6-gate acceptance battery** from the London-breakout agent's `optimizer.py`, rewritten by us:
   OOS PF ≥ 1.15, ≥60% profitable walk-forward windows, MC p95 DD ≤ 0.20, cost-stress PF ≥ 1.05, sample ≥ 200,
   parameter-plateau check. Note the placebo gate from `validatedstrategies` as the one we currently lack.
7. **Re-run the ORB family against a random-entry placebo.** If the placebo distribution matches our real
   distribution, we have been paying spread to express a coin flip.

## 6 · Method notes for the next agent

- GitHub search **ANDs** its terms — keep queries to 2–4 words or you silently get zero hits.
- Rate limits unauthenticated: search ~10/min, core ~60/hr, per IP, shared. Serialise, ~7s between search calls.
  Cost is ~5 requests per repo (search, README, tree, 1–2 raw files) → ~10 repos per run at full budget.
- Fetch the tree first, then open the file the **tests import**. `trading-orb` ships a stale `orb_strategy.py`
  next to the `backtester_v2.py` that actually produced its numbers; the README described neither.
- Always check the licence. `AI-NOTICE` / "no AI ingestion" / paid licence → describe the method, never copy.
