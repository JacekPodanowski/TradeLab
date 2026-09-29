# Formations

Market formations we are researching: one file per formation, `formations/<id>.yaml`. The Researcher subagent proposes them, and the Manager decides which enter. The Formationer (a Python tool) tests them on 5 years of history, and the Researcher reviews its results ([docs/AI_TEAM.md](../docs/AI_TEAM.md#formationer-python-tool-formerly-the-patterner)). Candidates found by discovery go to `formations/discovered/`. Results: `results/formations/<id>.md`.

A formation is **detectable** (the same TSF expressions and indicators as strategies, [docs/STRATEGY_FORMAT.md](../docs/STRATEGY_FORMAT.md)) and makes a **claim** we can check.

```yaml
formation: "1"
id: pdh_sweep_reversal                 # [a-z0-9_]+, equals the file name
name: Previous-day high/low sweep and reversal
kind: reversal                         # reversal | continuation | breakout | timing | flow
source:
  type: paper                          # paper | book | lead | practitioner | discovered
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
```

Rules:
- One idea per file. The claim is specific enough to be wrong.
- Every occurrence counts against the baseline (random moments at the same hour and regime).
- The multiple-testing total includes every formation and every discovery candidate ever tested.
