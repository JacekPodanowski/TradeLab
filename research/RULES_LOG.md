# RULES_LOG.md: the Inventor's log of the gate, archive and "good strategy" rules

Kept by the Inventor (INVENTOR.md → Rules steward; owner, 2026-10-27). It exists so a good strategy is never lost too
early and a rule that was tried and failed is not tried again. Newest first. Every change: date, rule, before → after,
why, the evidence (versions it keeps or loses, by name), **check by <date + 3 days>**, then the result written on that date.

## Rescue list (archived by a rule in the last 14 days, profitable in every period or `weak`; restore or say why not)

| version | archived by | why it may be good | decision |
|---|---|---|---|
| nas100_macd_session@v1 | 6-month check (2026-10-27) | -13.3R on 57 trades is still a `fail` under fail_z; v2-v4 8 of 10 years positive | Inventor 2026-10-27: stays archived: a real fail (interval below 0), v3/v4 3Y never reached 100 trades |
| usdjpy_spx_selloff_rebound@v1 | 6-month check (2026-10-26) | 6 months -7.1R on 31 is `weak` under fail_z; 10Y at 3x slippage +31R on 593 | **restored** (Inventor 2026-10-27); not proven (3Y lo -0.04), off the gold / NAS100 bet |
| keltner_d1_trend@v1-v3 | best-year share (2026-10-26: 47 / 43 / 45%) | v2 3Y +0.31 [+0.03] on 184, 5Y +0.28 [+0.07], 10Y +0.12 [-0.01] on 539; the other years earn +0.06..+0.08R/tr | **restored** (Inventor 2026-10-27); v5 in the day plan |
| xauusd_h4_donchian@v8, xauusd_h4_breakout_ema@v4 (+ v2-v7) | best-year share (gate verdict, not yet moved; off the demo 2026-10-27) | proven, every interval above 0, timing p 0.001; 2025 is 40-41% of the total, the other years +0.17 / +0.20R/tr | kept by the 2026-10-27 rule fix; donchian v8 back to the demo (Executor) |
| pgo_breakout_f, pgo_exact_f, index_sma200_timing, xrp_d1_*_wide, xrp_d1_bb_breakout | best-year share (2026-10-26) | the new rule would keep them (others earn ≥ 0.03R/tr) | not restored: 3Y interval below 0 (pgo -0.10 / -0.07, xrp_wide -0.06 / -0.16) or 3Y under 100 trades (index_sma200 29, xrp_bb 22): no road to proven |
| xrp_d1_bb_breakout_wide@v1 | best-year share (2026-10-26: 48%) | every period profitable (10Y +0.25 [+0.04] on 235), 3Y / 5Y intervals touch 0 | **restored** (Inventor 2026-11-01) for one fix: v2 = v1 + a 1-daily-ATR stop, the change that made keltner_d1_trend v7 work |
| ger40_h1_dual_ma_long_trend (proven) | not archived: v1-v7 `weak` | one bad half-year (-8 to -14R on 43 trades), 10Y +25..+86R at 3x slippage | stays; counted working |

## Log

- **2026-10-27 23:20 · Best-year share: archive only when the other years don't pay** (Inventor (Opus 5.5); src/tradelab/archive.py
  `judge`, test_archive.py). Before: best year ≥ 40% of the 10Y total → archive. After: ≥ 40% **and** the 10Y total without
  that year under `min_r_trade` (0.03R) a trade over all 10Y trades (conservative). Why: gold's +60% 2025 lifts any gold trend
  rule's best year over 40% while its other nine years still pay; the rule had taken two proven strategies off the demo
  (xauusd_h4_donchian v8: 41%, the rest +0.20R/tr; xauusd_h4_breakout_ema v4: 40%, +0.17R/tr) and the proven tokyo_fix_gotobi v1
  (43%, +0.044R/tr). Replay on GATE.md's 84 versions: 19 archive → keep (tokyo v1-v3, donchian v2-v5/v7/v8, breakout_ema v2-v4,
  eu_close v1/v3/v6, golden_master v2/v8/v10, crypto_donchian v4), every one with 3Y and 10Y above 0 a trade (10Y +0.08..+0.34);
  0 keep → archive; still archived: golden_master v1/v4 (105% / 112%), keltner_d1 v4 (rest +0.014), three_red, xauusd_forecast_to_fill.
  `keep` is not `working`: the proven bar still decides. **Check by 2026-10-30:** did a kept version lose its next 1Y cell or its
  demo month, or did the new rule keep one whose 3Y interval later fell below 0? Then raise the rest bar (e.g. working_r × 2).
  **Checked 2026-10-31 (Inventor (Opus 5.5)): stays.** No kept version got a new 1Y cell or lost a 3Y interval since (no backfill
  of those versions moved; golden_master v2 3Y lo still +0.024, donchian v8 +0.507R/tr on 112); donchian v8's demo has too few
  trades to read (SUMMARY.md 2026-10-30). Nothing bad got through. Next look 2026-11-06, with the next 1Y cells.

- **2026-10-27 · 6-month check: fail only when significantly bad** (owner session, Sonnet 5.5; control/gate.yaml `fail_z: 1.645`,
  research/gate.py `holdout_verdict`). Before: fail = 10+ trades and R at or below 0 (a coin flip on 10-40 trades). After:
  fail = R under -1.645 x sd x sqrt(trades) (sd = the version's own R a trade over 10Y; 1.0 when unknown), `weak` = at or
  below 0 inside the noise (kept, not counted as passed). Why: ger40_h1_dual_ma_long_trend v1..v7 (a proven strategy, 10Y
  +25..+86R at 3x slippage) all failed on the same 43 trades, one bad half-year judged 7 times; nas100_macd_session v2-v4,
  golden_master v4-v10 and index_orb v3/v6 failed on -1.5 to -8R, inside the noise. On the Lab's data with sd = 1.0, of 25
  fails 20 become `weak`, 5 stay `fail` (eu_close v2 -11.9R/37, ger40 v6/v7 -14R/43, golden_master v1 -8.5R/19, nas100_macd v1
  -13.3R/57). **Check by 2026-10-30:** did a `weak` version later lose on the demo, or did a `fail` get through?
  **Checked 2026-10-31 (Inventor (Opus 5.5)): stays.** The `weak` ones on the demo (ger40_h1_dual_ma v6 / v7: 8 and 7 trades in
  16 days, W-LOWN) are too young to read; no `fail` reached the demo; gold_friday v3 (`weak`, -0.7R on 22) is now working on
  every other check. Next look 2026-11-06.
- **2026-10-27 · GATE.md shows what the Lab really does** (research/gate.py `judged`): the old `result` column was the 6
  months alone, so keltner_breakout v2-v5 and v7 read "pass" while archive.judge archives them for 3x-slippage -15..-268R.
  New column "the Lab does" = archive.judge's verdict. No behaviour change. Check: none.
- **2026-10-27 · `archive.proof_trades` 100 added** (control/evidence.yaml; min_trades 50 stays for archiving only): the
  placebo and stress jobs, the better-version switch, the luck and holding verdicts read proof_trades. Why: the 50 let
  proofs and champion switches run on 50 trades (CLAUDE.md Never: 100 to conclude); 4 tests were red. Check by 2026-10-30:
  `tradelab doctor` and the tests green. **Checked 2026-10-31: stays** (no red test names proof_trades in results/TESTS.md).

## Open questions for the Inventor (found in the 2026-10-27 review; decide with the Lab's history, then log)

1. `gate.enable()` (not called anywhere yet) picks a family's champion by the highest 6-month R: that tunes on the holdout.
   Do not wire it as it is; pick by the swing score and use the 6 months only as a veto.
2. The sealed 6 months is opened for every version (`open_all`), about 10 a cycle: the holdout stops being a holdout
   when each family has 5-15 versions that all read the same half-year. Count the openings per family; consider opening
   only the family's best version by the swing score.
3. "Positive years" counts a year with one trade; `best_share` is empty when the 10Y total is at or under 0. Define a
   minimum of trades per year before it counts.
4. `supertrend_ema200_trend@v3` shows a 3x-slippage run of `+0.0R 0tr`: a stress job that found no trades is read as
   "no stress result"; find out whether the job failed.
5. The 3x-slippage bar tests the version's total, not R a trade: keltner v7 reads -268R on 6809 trades while "passing".
6. **Identical tracks counted twice** (Inventor 2026-10-29): a fixed-time rule on M1 and M5 (tokyo_fix_gotobi_fade v1) gives the
   same trades on both; the ALL rows, placebo, gate and luck pool 2,340 trades where 1,170 are unique (interval √2 too narrow).
   On one timeframe's tracks it still passes (USDJPY M5 10Y +0.108 ±0.039 on 585, EURJPY +0.075 ±0.037), so no verdict changes today; the fix (pool unique
   trades, or validate refuses the pair) is For the Developer's top item. Until then such a version is judged on one timeframe's
   track rows in backtests.csv, never the ALL row. Check by 2026-11-01: built, or how many kept versions carry duplicate tracks.
   **Checked 2026-11-01 (Inventor (Opus 5.5)): half done.** backtests.csv pools unique trades (tokyo_fix_gotobi_fade v1 3Y 354, not 708), but GATE.md's "the Lab does" (archive.judge) still reads 708 on 3Y and 2,340 on 10Y: the archive and gate read the doubled count. No verdict changes (its unique intervals stay above 0: 3Y +0.177 [+0.094] on 354, 10Y +0.091 [+0.055] on 1,170), and tokyo_fix_gotobi_fade is not counted (tokyo v5's bet). The rest goes to For the Developer (top). Next look 2026-11-04.
   **Built 2026-11-01 (Developer, Sonnet 5.5):** the BACKFILL grid (`Backfill.grid`, so BACKFILL.md, `archive.judge`, the panel and the proven-version test) now takes a trade seen on an earlier timeframe of the same symbol out of the later track's count, mean and SD (`backfill.unique_summaries`, read from the result files, cached by file time). Not covered: placebo / stress pools and luck still read their own cells.
   **Built 2026-10-31 (Developer):** `metrics.backtest_versions` pools unique (symbol, open, side) trades; a version with duplicates has an empty swing score on its ALL row until a track is dropped. Placebo/luck read their own cells, not covered.
