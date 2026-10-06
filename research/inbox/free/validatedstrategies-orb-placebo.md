# validatedstrategies-orb-placebo

Searched: web (validatedstrategies.com ORB page, placebo test page, framework page, graveyard page). Result: 1 item (the ORB XAUUSD report). Blocked or empty sites: validatedstrategies.com (proxy blocks it; all content from search snippets and mirrors).

## 1 · NOT-TO-TRADE · Gold NY Opening-Range Breakout retired by placebo gate
**Rules:** entry, stop, exit, filters, timeframe, symbol (exact; "unknown" where the source doesn't say)
- **Symbol / timeframe:** XAUUSD (gold), M5 bars (Dukascopy spot BID).
- **Opening range (OR):** high/low of M5 bars in `[13:30, 14:00)` UTC (NY 09:30–10:00 ET).
- **Entry:** on the first bar ≥ 14:00 UTC that breaks OR high (long) or OR low (short). One trade per session.
- **Stop:** opposite side of the OR (R = OR width).
- **Target:** 2R (fixed). Abandon if no break by 17:00 UTC. Exit remainder at last bar ≤ 21:00 UTC.
- **Cost model:** 0.40 $/oz round-turn (spread + slippage ≈ 30–50 points; 1 pt = $0.01). 2× cost stress = 0.80 $/oz.
- **Sensitivity variants (reported, not gated):** stop ∈ {range, fixed 0.5×OR}, target ∈ {2R, EOD} → 4 variants. DSR multi-test budget `N_TRIALS=4`.

**Source:** Validated Research Team, "Opening Range Breakout (XAUUSD) Backtest: 2/11 Gates (2026-06-19)", https://validatedstrategies.com/strategy/ORB (also /strategy/orb-xauusd, /graveyard/opening-range-breakout). Page text and numbers from search-indexed content (site blocked by proxy).

**Evidence:** data, period, trades or events, effect, costs, out of sample / live, replicated?
- **Data:** Dukascopy spot XAU/USD M5, 2017-01-03 → 2026-06-19 (670,927 bars, 2,390 valid NY sessions).
- **Trades:** 2,390 (primary config). Win rate: 42.1%.
- **Primary results (range/2R):** PF 0.934, Sharpe −0.20, max drawdown −72.7%, net −$2,274.
- **Variants:** range/EOD PF 0.978 (−$752); fixed 0.5×OR/2R PF 0.548 (−$4,989); fixed 0.5×OR/EOD PF 0.596 (−$4,919).
- **Gate scorecard (2/11 passed):**
  1. Minimum sample (2,390 trades) ✓
  2. PF ≥ 1.20 (0.934) ✗
  3. Sharpe ≥ 0.6 (−0.20) ✗
  4. Max DD ≤ 12% (−72.7%) ✗
  5. Positive ≥ 60% of periods (40% years positive) ✗
  6. Bootstrap LB Sharpe > 0 (95% LB Sharpe −0.75) ✗
  7. **Placebo beats p95** (real PF 0.934 vs placebo p95 0.950) ✗
  8. 2× cost stress PF > 1.0 (0.695) ✗
  9. Deflated Sharpe positive (SR̂ −0.20 vs SR₀ 0.52, DSR=0.004) ✗
  10. No component > 40% (max year share 43%) ✗
  11. Walk-forward OOS ≥ 0.9× IS (OOS/IS PF 1.22) ✓
- **Placebo detail:** random-permutation of trade-direction labels (long/short), ≥200 permutations. Real PF 0.934 sits **below** the placebo 95th percentile (0.950). Only 11.5% of random runs beat the real strategy. The direction signal carries no information.
- **Walk-forward:** IS PF 0.89, OOS PF 1.08 (ratio 1.22) — the only gate passed besides sample size.
- **Verdict:** RETIRE ARCHETYPE (no v2). Pre-registered rule: placebo fail → retire, no parameter search, no alternate window, no filter overlay.
- **Replicated?** The site publishes `results.json` and `run.py` (sim) per strategy; the gatelib is at `backtests/_shared/gatelib.py` (same battery that retired Carry, NMR, D1-trend, basket-grid, V6/CORE, Fury, TPB). No independent replication found.

**Critique:** what could make it look better than it is
- The single passing gate (walk-forward OOS) is an artefact of the split: OOS PF 1.08 vs IS 0.89 is a lucky split, not a robust edge (the overall PF is still < 1).
- Cost model (0.40 $/oz RT) is realistic for Dukascopy BID M5, but CFD retail spreads are often wider; the 2× cost stress (0.80) already kills it (PF 0.695).
- The placebo is the kill shot: the strategy's directional signal is indistinguishable from a coin flip. This is not a "costs ate the edge" case — the edge is absent.
- The 11-gate battery is pre-registered (locked before OOS inspection), which is a methodological strength. The same framework caught Carry (PF 0.844, 33% of sign-permutations beat it) and ETH/BTC pairs (58% beat it).
- Data is Dukascopy spot M5, not CFD-adjusted; swap/rollover not modelled (held intraday only, so minimal impact).
- The "42.1% win rate" in the headline card appears to be a typo — the text says realised win rate falls short of the ~33% breakeven for 2R/range stop, implying win rate < 33%.

**Survives costs?** No. PF 0.934 < 1.0 before the 2× cost stress. At 1× cost it loses −$2,274 over 2,390 trades; at 2× cost PF drops to 0.695. The strategy pays spread to express a non-signal.

**Next step:** what TradeLab should test
- **Do not test this ORB variant on XAUUSD.** The placebo result is a falsification of the directional edge, not a parameter-sensitivity issue. The pre-registered rule explicitly forbids v2, alternate windows, or filter overlays — that path manufactures false positives.
- **Adopt the 11-gate battery (especially gate 7 placebo) for TradeLab's own validation.** The gatelib (`backtests/_shared/gatelib.py`) is the reference implementation. Key gates to replicate:
  1. Minimum sample (≥ 200 trades/periods)
  2. PF ≥ 1.20
  3. Sharpe ≥ 0.6
  4. Max DD ≤ 12%
  5. Positive periods ≥ 60%
  6. Block-bootstrap lower-bound Sharpe > 0
  7. **Placebo: real PF > 95th percentile of ≥ 200 random-direction permutations** (the kill shot)
  8. 2× cost stress PF > 1.0
  9. Deflated Sharpe > 0 (Bailey & López de Prado 2014, with honest `n_trials`)
  10. No single year/component > 40% of profit
  11. Walk-forward OOS PF ≥ 0.9 × IS PF
- **Test the placebo gate on TradeLab's current ORB strategies** (e.g., `index_orb`, `nas100_orb_retrace`, `us_open_orb`, `xtiusd_pit_orb`). If any fail gate 7, retire them per the same rule.
- **Check whether the placebo implementation permutes trade-direction labels** (long↔short) or signal signs — the site says "randomly permute the trade-direction labels, or randomly flip the sign of each signal". Use the same in TradeLab.

## Good places for future searches
- https://validatedstrategies.com/strategy/ORB — the ORB XAUUSD report (blocked by proxy; content captured via search snippets)
- https://validatedstrategies.com/research/the-placebo-test — placebo methodology page (accessible; explains the random-permutation design)
- https://validatedstrategies.com/framework — 11-gate framework specification (accessible; gate thresholds and rationale)
- https://github.com/validatedstrategies (inferred org) — likely hosts `backtests/_shared/gatelib.py` and per-strategy `run.py`/`results.json`. Search GitHub for "validatedstrategies gatelib" or "backtests/_shared/gatelib.py" to find the repo.
- https://walkforwardhq.com/orb/ — independent 47.5M-variant ORB study with coin-flip placebo across 7 markets (incl. gold); reaches same conclusion: no market-variation pair beats the placebo after multiple-testing correction.