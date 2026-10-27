# RULES_LOG.md: the Inventor's log of the gate, archive and "good strategy" rules

Kept by the Inventor (INVENTOR.md → Rules steward; owner, 2026-10-27). It exists so a good strategy is never lost too
early and a rule that was tried and failed is not tried again. Newest first. Every change: date, rule, before → after,
why, the evidence (versions it keeps or loses, by name), **check by <date + 3 days>**, then the result written on that date.

## Rescue list (archived by a rule in the last 14 days, profitable in every period or `weak`; restore or say why not)

| version | archived by | why it may be good | decision |
|---|---|---|---|
| nas100_macd_session@v1 | 6-month check (2026-10-27) | -13.3R on 57 trades is still a `fail` under the new rule; but 8-10 of 10 years positive in v2-v4 | Inventor: read why, keep archived unless BACKFILL.md shows every period above 0 |
| usdjpy_spx_selloff_rebound@v1 | 6-month check (2026-10-26) | 6 months -7.1R on 31 trades is `weak` under the new rule; 10Y at 3x slippage +31R | Inventor: restore (`tradelab archive restore strategy usdjpy_spx_selloff_rebound`), check why the last half-year lost |
| ger40_h1_dual_ma_long_trend (proven) | not archived: v1-v5 become `weak`, v6-v7 stay `fail` | one bad half-year (-8 to -14R on 43 trades), 10Y +25..+86R at 3x slippage | stays; the Inventor picks the best version and fixes the cause of the half-year |

## Log

- **2026-10-27 · 6-month check: fail only when significantly bad** (owner session, Sonnet 5.5; control/gate.yaml `fail_z: 1.645`,
  research/gate.py `holdout_verdict`). Before: fail = 10+ trades and R at or below 0 (a coin flip on 10-40 trades). After:
  fail = R under -1.645 x sd x sqrt(trades) (sd = the version's own R a trade over 10Y; 1.0 when unknown), `weak` = at or
  below 0 inside the noise (kept, not counted as passed). Why: ger40_h1_dual_ma_long_trend v1..v7 (a proven strategy, 10Y
  +25..+86R at 3x slippage) all failed on the same 43 trades, one bad half-year judged 7 times; nas100_macd_session v2-v4,
  golden_master v4-v10 and index_orb v3/v6 failed on -1.5 to -8R, inside the noise. On the Lab's data with sd = 1.0, of 25
  fails 20 become `weak`, 5 stay `fail` (eu_close v2 -11.9R/37, ger40 v6/v7 -14R/43, golden_master v1 -8.5R/19, nas100_macd v1
  -13.3R/57). **Check by 2026-10-30:** did a `weak` version later lose on the demo, or did a `fail` get through?
- **2026-10-27 · GATE.md shows what the Lab really does** (research/gate.py `judged`): the old `result` column was the 6
  months alone, so keltner_breakout v2-v5 and v7 read "pass" while archive.judge archives them for 3x-slippage -15..-268R.
  New column "the Lab does" = archive.judge's verdict. No behaviour change. Check: none.
- **2026-10-27 · `archive.proof_trades` 100 added** (control/evidence.yaml; min_trades 50 stays for archiving only): the
  placebo and stress jobs, the better-version switch, the luck and holding verdicts read proof_trades. Why: the 50 let
  proofs and champion switches run on 50 trades (CLAUDE.md Never: 100 to conclude); 4 tests were red. Check by 2026-10-30:
  `tradelab doctor` and the tests green.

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
