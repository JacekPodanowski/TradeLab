# Formations

Market formations we are researching: one file per formation, `formations/<id>.yaml`. The Researcher subagent proposes them, and the Executor decides which enter. The Formationer (a Python tool) tests them on the 10 years of history before the holdout, and the Researcher reviews its results ([docs/AI_TEAM.md](../docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner)). Candidates found by discovery go to `formations/discovered/`: the scan (`src/tradelab/formations/discover.py`, the scans listed in `control/discover.yaml`) clusters the price paths before large moves and counts every cluster in the multiple-testing total before any test (its table: `results/formations/discover/<scan>.md`); after each scan the candidates with ≥ 100 members and a shape said in plain words are filed there by the Lab (`source.type: discovered`, detected by the `shape` indicator, a chart in `results/charts/<id>_shape.svg`), each named after its candidate id, so its test is the trial the scan already counted, never a second one. The scans are paced (one new scan only once every filed candidate has its verdict) and `results/formations/discover/INDEX.md` lists every scan, its count and its verdicts. Results: `results/formations/<id>.md`.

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
  move_atr: 1.0                        # the target, in ATR: the claim is traded with a 1-ATR stop and this target
  probability: 0.55                    # claimed share of occurrences reaching it (optional)
status: untested                       # untested | testing | confirmed | rejected | needs_more_data
results:                               # written by the Formationer only, with status (never by hand)
  tested: 2026-09-30
  period: 2016-03 .. 2026-03           # the 10 years before the 6-month holdout
  events: 713                          # occurrences, windows never overlapping
  excess_r: 0.142                      # the claim's trade in R before costs minus the same trade on baseline bars
  ci: [0.061, 0.223]                   # 90%, day-clustered (excess_atr / ci95: older studies)
  p: 0.00038
  q: 0.0128                            # Benjamini-Hochberg over every test ever run (gate decide.formation)
  hit: 0.405                           # share reaching the target before the stop ...
  baseline_hit: 0.739                  # ... and the baseline's share
  backtest: {trades: 713, e_r: -0.092, ci: [-0.16, -0.024], pf: 0.89, total_r: -65.6}   # after costs; screen: true without an FDR edge
  warnings: [...]                      # claim warnings (below)
  why: "edge +0.14 R (q 0.013) doesn't pay: -0.09R after costs"
  # inverse: {id, status, file}        # when the market moved AGAINST the claim: its inverse was tested (below)
  report: results/formations/<id>.md
```

The Formationer (`src/tradelab/formations/`, [AI_TEAM.md](../docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner)) changes only `status` and `results`; every other line stays as written. To re-test a formation, set its `status` back to `untested` (the old test still counts in the FDR total).

Rules:
- One idea per file. The claim is specific enough to be wrong.
- **A claim that can measure something:** a horizon of at most ~50 bars of each timeframe (a 2-day claim belongs on H1, not M15), and a target that random bars don't reach before a 1-ATR stop most of the time. The report warns otherwise.
- **An edge on one market only:** pooled over its tracks a formation may show nothing while one symbol shows a clear edge (the report's by-track rows). Test that as a new formation on that symbol: it counts as a new test, so it's honest.
- Every occurrence counts against the baseline (random moments at the same hour and regime).
- **An effect that fires every day at the same hour can't be a formation:** its baseline is that same hour on earlier days, so it is measured against itself. Test it as a strategy (`strategies/`), after costs.
- **Rejected formations go to `archive/`** (with their inverse when it is rejected too; their reports to `results/formations/archive/`): `tradelab archive formation <id> --why …`. Never loaded or re-tested; their tests stay in the ledger, so the multiple-testing count keeps them.
- The multiple-testing total includes every formation and every discovery candidate ever tested.

## More data: the widened copy

A test that ends `needs_more_data` because the full 10 years couldn't settle it (inconclusive, or too few events)
can't get more data from time: the study already reads every bar before the holdout. So the Lab writes **one
widened copy** by itself (owner, 2026-10-06; `src/tradelab/formations/widen.py`, every 10 minutes in the research
worker): `formations/<id>_wide.yaml` (`source.type: widened`), the same detection and claim on every active symbol
whose history is downloaded, and on the neighbouring timeframes (M15 / M30 / H1 / H4) where the horizon is 3 to 50
bars; a horizon in bars becomes the same time. Symbols stay when an archived formation with the same `detect`
already tested them; a `timing` formation keeps its timeframe (a calendar event has the same count on every one).
The copy is tested like any formation, a new trial in the FDR total, and is never widened again. Once it has a
verdict, `tradelab archive suggest` lists the original as superseded. Nothing to add (every symbol, no timeframe
the horizon allows) → the Formations page says "no more data": a strategy test or the archive.

## Strategies from formations

A formation with a good verdict becomes a strategy by itself (owner, 2026-10-09; `src/tradelab/formations/to_strategy.py`, run when a verdict is written and every 10 minutes by the research worker; EXECUTOR.md task 4 has the recipes): `confirmed`, a real edge whose trade fails (wider exits), or `needs_more_data` with the excess interval wholly above 0 and ≥ 100 trades in 3 years. The file is `strategies/<id>_f/v1.tsf.yaml` (`lineage.origin: formation`, `meta.source: formation <id>`, stop and target as tunable params), `{enabled: false}` in control/portfolio.yaml, tested by the backfill like any version; one strategy per formation and recipe. A file the validator refuses is not written: results/formations/STRATEGIES.md lists it for the Executor.

## Inverses

**The cost-aware stop** (I-015, 2026-10-02): an edge whose claim, traded with a 1-ATR stop, doesn't confirm is traded once more with a stop of 5 × its round-trip costs in ATR (between 1.5 and 4 ATR; fixed in advance, one extra test, the better verdict counts). On M5 a 1-ATR stop is often smaller than the costs, so this tests the claim, not the stop size. The file's `results.backtest` keeps both: `cost_atr` and `bracket` (`not needed` when the costs are small).

When a formation's market moves clearly **against** its claim (the same events traded the other way beat their own baseline and pass `decide.formation`: study 4 measures the inverse, it never negates the claim's excess, since a 1-ATR stop and a smaller target aren't symmetric), the Formationer marks it `rejected` ("moves the other way") and tests its **inverse** in the same step: the same detection and horizon with `claim.direction` reversed, as a trade after costs. It writes `formations/<id>_inverse.yaml` (`source.type: inverted`, `results.inverted_from`) with that verdict. Don't edit an inverse: change the original; the inverse is rewritten whenever the original is tested, and retired if a re-test no longer shows the move. It is never tested on its own (the same events and the same FDR trial as the original, so the total doesn't grow).

