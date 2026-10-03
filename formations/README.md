# Formations

Market formations we are researching: one file per formation, `formations/<id>.yaml`. The Researcher subagent proposes them, and the Manager decides which enter. The Formationer (a Python tool) tests them on the 10 years of history before the holdout, and the Researcher reviews its results ([docs/AI_TEAM.md](../docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner)). Candidates found by discovery go to `formations/discovered/`. Results: `results/formations/<id>.md`.

A formation is **detectable** (the same TSF expressions and indicators as strategies, [docs/STRATEGY_FORMAT.md](../docs/STRATEGY_FORMAT.md)) and makes a **claim** we can check.

```yaml
formation: "1"
id: pdh_sweep_reversal                 # [a-z0-9_]+, equals the file name
name: Previous-day high/low sweep and reversal
kind: reversal                         # reversal | continuation | breakout | timing | flow
source:
  type: paper                          # paper | book | lead | practitioner | discovered | inverted (written by the Formationer)
  ref: "Author (year), title"          # citation
  link: https://...                    # links and summaries only, no PDFs
  summary: >
    One or two lines: what the source says and on which data.
description: >
  What it looks like, in plain words.
market:
  symbols: [EURUSD, GBPUSD, XAUUSD]
  timeframes: [M5, M15]
  context_timeframes: [D1]
session: {timezone: Europe/London, windows: [["07:00", "17:00"]]}   # optional: where it is looked for
params: {lookback: 6, max_sweep_atr: 1.0}
indicators:
  atr: {fn: atr, length: 14}
  pd:  {fn: prev_day, rollover: "17:00", timezone: America/New_York}
detect:                                # the bar on which the formation is complete, per side
  long:  "lowest(low, $lookback) < pd.low and close > pd.low and close > open"
  short: "highest(high, $lookback) > pd.high and close < pd.high and close < open"
claim:                                 # what should happen next if the formation is real
  horizon: "2h"                        # or horizon_bars: 24
  direction: with                      # with = in the detected side's direction
  move_atr: 1.0                        # the move the claim is about, in ATR
  probability: 0.55                    # claimed share of occurrences reaching it (optional)
status: untested                       # untested | testing | confirmed | rejected | needs_more_data
results:                               # written by the Formationer only, with status (never by hand)
  tested: 2026-09-30
  period: 2016-03 .. 2026-03           # the 10 years before the 6-month holdout
  events: 713                          # occurrences, windows never overlapping
  excess_atr: 0.619                    # the move in the claimed direction minus the baseline's, in ATR
  ci95: [0.279, 0.959]                 # day-clustered
  p: 0.00038
  q: 0.0128                            # Benjamini-Hochberg over every test ever run (gate decide.formation)
  hit: 0.805                           # share reaching move_atr ...
  baseline_hit: 0.739                  # ... and the baseline's share
  backtest: {trades: 713, e_r: -0.492, ci95: [-0.56, -0.424], pf: 0.29, total_r: -350.6}   # only with an edge
  why: "edge +0.62 ATR (q 0.013) doesn't pay: -0.49R after costs"
  # inverse: {id, status, file}        # when the market moved AGAINST the claim: its inverse was tested (below)
  report: results/formations/<id>.md
```

The Formationer (`src/tradelab/formations/`, [AI_TEAM.md](../docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner)) changes only `status` and `results`; every other line stays as written. To re-test a formation, set its `status` back to `untested` (the old test still counts in the FDR total).

Rules:
- One idea per file. The claim is specific enough to be wrong.
- Every occurrence counts against the baseline (random moments at the same hour and regime).
- **An effect that fires every day at the same hour can't be a formation:** its baseline is that same hour on earlier days, so it is measured against itself. Test it as a strategy (`strategies/`), after costs.
- **Rejected formations go to `archive/`** (with their inverse when it is rejected too; their reports to `results/formations/archive/`): `tradelab archive formation <id> --why …`. Never loaded or re-tested; their tests stay in the ledger, so the multiple-testing count keeps them.
- The multiple-testing total includes every formation and every discovery candidate ever tested.

## Inverses

**The cost-aware stop** (I-015, 2026-10-02): an edge whose claim, traded with a 1-ATR stop, doesn't confirm is traded once more with a stop of 5 × its round-trip costs in ATR (between 1.5 and 4 ATR; fixed in advance, one extra test, the better verdict counts). On M5 a 1-ATR stop is often smaller than the costs, so this tests the claim, not the stop size. The file's `results.backtest` keeps both: `cost_atr` and `bracket` (`not needed` when the costs are small).

When a formation's market moves clearly **against** its claim (the event study passes `decide.formation` on the negated excess), the Formationer marks it `rejected` ("moves the other way") and tests its **inverse** in the same step: the same detection and horizon with `claim.direction` reversed, as a trade after costs. It writes `formations/<id>_inverse.yaml` (`source.type: inverted`, `results.inverted_from`) with that verdict. Don't edit an inverse: change the original; the inverse is rewritten whenever the original is tested, and retired if a re-test no longer shows the move. It is never tested on its own (the original's two-sided p-value is its test, so the FDR total doesn't grow).

