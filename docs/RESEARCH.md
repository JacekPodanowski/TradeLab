# Research: research mode, backfill, bar data, research jobs

Everything the Lab does in its free time. The statistics rules for changing strategies are in [EVOLUTION.md](EVOLUTION.md).

## Research mode

- **On by default.** The `research` worker (low CPU priority) always works in the background.
- Pause it for a set time on the panel's **Research** page (1 h, 3 h, 8 h, until hh:mm, "meditation" 2 h) or with `tradelab research off --for 3h`.
- Quiet windows (e.g. Mon–Fri 09:00–16:00 off) and one-off windows live in `control/research.yaml`; every change there is committed.
- Rule order: override > one-off window > recurring window > default. Windows may cross midnight; DST is handled.

## Formations

The worker alternates: one backfill cell, then one formation test from `formations/` (an event study against a baseline, then a mini-backtest), so both keep moving. Details: [AI_TEAM.md → Formationer](AI_TEAM.md#formationer-python-tool-formerly-the-patterner). Not built yet.

## Backfill

Fills an empty grid, one cell at a time: every strategy version × **active** symbol ([control/symbols.yaml](../control/symbols.yaml)) × timeframe × **1Y / 3Y / 5Y / 10Y** (owner, 2026-09-29; 1M was dropped as too short to say anything).

- **1Y is the goal:** every track gets its 1-year result first. Then **3Y for every track**. **5Y and 10Y run in the spare time, only on promising tracks:** those whose 3Y result is above 0R on at least 30 trades (`PROMISING_MIN_R` / `PROMISING_MIN_TRADES` in `src/tradelab/research/backfill.py`; a gate for more testing, not a verdict). Their cells show `held` until the 3Y result exists and `skipped` when it isn't promising. A new version jumps the queue; `tradelab research backfill --next family@vN` moves one to the front.
- **Steps, not a rolling window.** A cell's dates are fixed when it starts: 12 / 36 / 60 / 120 full months ending where the **holdout** begins. A done cell stays done.
- **The holdout** (the last 6 full months before the current month) is never backfilled, ranked or shown in BACKFILL.md: it is the sealed final exam ([EVOLUTION.md](EVOLUTION.md)). `tradelab research holdout family@vN --yes` runs a version's holdout cells for its final check; the result stays in `data/research/`, and every opening is recorded, because a second look is no longer out of sample. A cell dated under the old rule (ending inside the holdout) is re-dated when it next runs.
- A checkpoint after every month of data, so a pause never loses work. A failed cell retries once. An unreachable Trader pauses the cell without counting an attempt.
- Until the backtest engine exists (README Phase 3), cells cache their bars and wait as `blocked`. Progress: `results/BACKFILL.md` and the panel.
- **What the backtest engine gets** (the `Engine` interface in `src/tradelab/research/backfill.py`, I-001): a warm-up before the period (10 × each indicator's longest length, or `requirements.history_bars`, whichever is more), then every month's bars of **every timeframe the track reads plus M1**. It must fill at the next bar's open plus the cost model (bid bars: a long pays the ask, a short's stop and target trigger on the ask), measure R from that fill, and return `sd_r`, so BACKFILL.md shows the mean R per trade with a 95% interval next to every result.
- **Data check:** each cell counts its M1 bars per month. Months without bars (the broker's history starts later) or under half the median month get a data warning, shown as `!` in BACKFILL.md, so a "5Y" result on two years of bars can't pass as five years.
- **Reading BACKFILL.md:** `n<100` means too few trades to conclude anything ([EVOLUTION.md](EVOLUTION.md)).

## Bar data (M1 is the base)

- Only **M1** bars are downloaded, kept in `data/bars/<broker>/<symbol>/M1/<yyyy-mm>.csv.gz` with `coverage.json`. Every other timeframe is built from them, so all timeframes come from one source: M5 … H1 on UTC hours, **D1 and H4 on the symbol's trading day** (`trading_day:` in control/symbols.yaml: 17:00 New York for FX, metals, index and energy CFDs, the UTC day for crypto), like the broker's charts. A bar is returned only when complete; one that opens on a month's last evening belongs to that month. About 300 MB for 5 years × ~10 symbols.
- Bars come through the Trader (`GET /bars`, default `LAB_BARS_SOURCE=trader`), or from the broker with the Lab's own login (`LAB_BARS_SOURCE=broker`).
- **Bulk download:** `scripts/history_download.py` fills the cache from the broker ahead of the backfill, from **2016-01-01** (about 10 years; later runs only add): 5 symbols at a time, one connection each, well under the broker's request limit (slower by itself when throttled, saved every month; `--status` shows progress). `scripts/history_download_loop.sh` reruns it after a crash. One source only, the broker; what else we checked: [research/DATA_SOURCES.md](../research/DATA_SOURCES.md).
- **The backtest resolves a bar that touches both the stop and the target with its M1 bars**; when a single minute still touches both, the stop goes first (results can only be too pessimistic), and those cases are counted.
- No historical ticks. The Trader records live ticks and spreads from now on, for the cost model and the backtest–live comparison.

## Research jobs (planned, Phase 3)

`control/jobs/*.yaml` let the Manager use the Lab as an instrument:

```yaml
job: sweep                      # backtest | sweep | walkforward | compare | replay
target: index_orb@v2
params: {rr: [2, 3, 5, 10], range_minutes: [5, 15]}
period: {from: 2025-01-01, to: 2026-09-30}
question: "Is 10R still best on NAS100 after costs in 2026?"
```

The answer appears in `results/jobs/<id>.md` with a compact table and a chart. Every variant a job tries counts toward the evolver's multiple-testing total, and no job may use the 6-month holdout ([EVOLUTION.md](EVOLUTION.md)).
