# TSF: Trading Strategy Format, v1.2

**TSF 1.1** (2026-09-29) adds optional blocks for staged entries, scores, higher-timeframe states, managed exits with enforced limits, rounding, golden tests and mirror symmetry. It came out of the exchange with the partner project ([docs/PARTNER.md](PARTNER.md)). A `tsf: "1.0"` file stays valid as it is; set `tsf: "1.1"` to use the new blocks (§3.15). **TSF 1.2** (2026-10-09, T-66) says what each parameter is and how far the evolver may move it: a `role:` per tune entry, default stop and target ranges, `fixed:` and `constraints:` (§3.11); 1.0 and 1.1 files load unchanged. The engine that runs these files is `src/tradelab/strategy/`, and `tradelab validate` checks them.

TSF is a single YAML file (`*.tsf.yaml`) that fully describes one version of an intraday strategy.
It is designed to be:

- **Portable.** No account numbers, lot sizes or broker symbol names. It runs on any broker account.
- **Readable.** Keywords like `open`, `close`, `trigger`, `filters`, `stop_loss` read almost like English.
- **Evolvable.** The author declares which parameters the bot may tune and in which ranges. The bot never edits a file; it writes a new version.
- **Powerful when needed.** An optional `python:` block adds custom indicators, conditions or a full `on_bar` hook. Files are shared between trusted people and reviewed before use.
- **Can't break the trader.** Strategies only emit Signals. Orders, stops and position management always stay in the tested foundation layers.

---

## 1. File skeleton

```yaml
tsf: "1.1"            # format version (required): "1.0" or "1.1"

meta:        {...}    # identity, author, description, lineage
market:      {...}    # symbols and timeframes
session:     {...}    # when entries are allowed; when to go flat
params:      {...}    # named numbers used anywhere as $name
indicators:  {...}    # computed series
filters:     [...]    # conditions that must ALL be true to open anything
open:        {...}    # entry triggers per side (long / short)
close:       {...}    # stop-loss, take-profit, trailing, exit signals, time exits
risk:        {...}    # sizing overrides and limits (optional)
evolution:   {...}    # what the bot may change (optional; missing = frozen)
learn:       {...}    # extra values to record for analysis (optional)
overrides:   {...}    # per-symbol and/or per-timeframe changes (optional)
python: |             # custom code (optional; reviewed before use)
  ...
# TSF 1.1, all optional (§3.15):
states:      {...}    # named higher-timeframe states: bias = long / short / none
evaluation:  {...}    # when rules run: on_bar_close (the only mode built)
rounding:    {...}    # how SL/TP are rounded to the tick
requirements: {...}   # minimum history; a track without it is not evaluated
shadow:      [...]    # counterfactual outcomes recorded per trade
examples:    [...]    # golden tests, run by `tradelab validate`
```

Sections are evaluated in this order on **every closed bar** of each timeframe in `market.timeframes` (each symbol × timeframe is its own **track**):

```
session window? → filters → open.<side>.trigger → risk checks → order
                  (for open positions) → close rules → position management
```

---

## 2. Core conventions

| Rule | Meaning |
|---|---|
| **Closed bars only** | The engine evaluates when a bar **closes**. `close` is the last closed bar's close; the forming bar is never visible. Signals can't repaint. |
| **Bar time = close time** | A bar's time is its **close** time in `session.timezone`. The M5 bar covering 09:30–09:35 has time `09:35`. (Brokers give the open time; the engine converts.) |
| **Lookback** | `close[0]` = `close` = last closed bar, `close[1]` = the bar before, and so on. |
| **Parameters** | `$name` inserts `params.name` anywhere: in expressions, indicator arguments and numbers. |
| **Symbols** | Logical names such as `EURUSD`, `XAUUSD`, `US30`, `NAS100`, `GER40`, `BTCUSD`, `ETHUSD`. They are mapped to broker names in `config/brokers/*.yaml`. |
| **Time** | Times are `"HH:MM"` in `session.timezone`, which must be an IANA zone (`Europe/London`, `America/New_York`, `UTC`). DST is handled automatically. |
| **Distances** | Use price expressions or the helpers `atr`-multiples, `pips(n)`, `points(n)`, `pct(n)`. Never raw lots. |
| **Sides** | `long` and `short`. Any block that takes a per-side value accepts either one value (used for both sides) or `{long: …, short: …}`. |

---

## 3. Sections

### 3.1 `meta`

```yaml
meta:
  id: london_breakout          # family id: [a-z0-9_]+, unique per library
  version: 1                   # integer; the file name is v<version>.tsf.yaml
  name: London Asian-Range Breakout
  author: jacek
  created: 2026-09-28
  scope:                       # REQUIRED: general or adjusted (see §3.1a)
    type: general
  description: >               # REQUIRED first line: [GENERAL] … or [ADJUSTED: …] …
    [GENERAL] Works on: EURUSD, GBPUSD, XAUUSD.
    Trade the break of the Asian session range at the London open.
  tags: [breakout, session, forex, gold]
  lineage:                     # empty for originals; filled in by the evolver for v2+
    parent: null               # e.g. "london_breakout@v1"
    origin: human              # human | lab | fork | specialize | invert | formation | harvester | evolver (the climb, T-69); others refused
    changes: []                # see docs/EVOLUTION.md §5
```

### 3.1a General vs adjusted strategies

One strategy idea can exist in two forms:

| | **General** | **Adjusted** (specialized) |
|---|---|---|
| Purpose | Test the idea on many symbols and find its **favourites** | Squeeze the most out of the idea on **one symbol or one symbol group** |
| Id | `<name>` e.g. `london_breakout` | `<name>_<tag>` e.g. `london_breakout_au` (gold), `index_orb_nas100`, `rsi2_reversion_fx` |
| `meta.scope.type` | `general` | `adjusted` |
| Symbols | Any list | Only the symbols in `scope.adjusted_for` |
| Parameters | One set that is "good enough everywhere" | Tuned on that symbol's or group's data only |
| Evolves | Yes, as its own family (own versions, own 10-version cap) | Yes, as its own family (own versions, own 10-version cap) |

**General file:**

```yaml
meta:
  id: london_breakout
  scope:
    type: general
  description: >
    [GENERAL] Works on: EURUSD, GBPUSD, XAUUSD.
    ...
```

**Adjusted file** (folder `strategies/london_breakout_au/`):

```yaml
meta:
  id: london_breakout_au
  scope:
    type: adjusted
    base: london_breakout@v1          # the general version it was derived from
    adjusted_for:
      group: au                       # a tag from config/symbol_groups.yaml, or omit for a single symbol
      symbols: [XAUUSD]               # exactly what it trades; market.symbols must be a subset
    why: >                            # one or two lines: what is different about this market
      Gold's Asian range is ~2x wider relative to its daily ATR and it keeps moving into the
      NY open, so the range filter, entry window and target are re-tuned for XAUUSD.
  description: >
    [ADJUSTED: gold (XAUUSD)] Based on london_breakout@v1.
    ...
```

Rules (checked by `tradelab validate`):

- `meta.scope` is required. The first line of `description` must match it: `[GENERAL] Works on: …` or `[ADJUSTED: <group or symbol> (<symbols>)] Based on <base>.` That way anyone reading the file, including the bot, the Executor or a friend you share it with, sees immediately what it is for.
- An adjusted file may only trade symbols listed in `scope.adjusted_for.symbols`, and its id must be `<base family>_<tag>`.
- The `tag` is either a group from `config/symbol_groups.yaml` (`au` = gold, `ag` = silver, `fx` = forex majors, `jpy` = yen pairs, `usidx` = US indices, `euidx` = EU indices, `crypto`) or a single lowercase symbol (`nas100`, `eurusd`).
- An adjusted file is a complete standalone file. It doesn't "inherit" at runtime, so it can be shared on its own. `base` is only there to record where it came from.

**`overrides` vs adjusted.** Use `overrides:` (§3.13) for *practical* per-symbol differences that belong to the general idea: trading hours, time zone, crypto weekends. Use an **adjusted strategy** when a symbol deserves its **own tuning and its own track record**.

**Favourites.** A general strategy keeps track of which symbols suit it:

- The analyzer maintains a live **fit** table for every variant: per **symbol × timeframe** track (e.g. `EURUSD@M15`), plus per symbol and per timeframe totals, with N, E, CI and a verdict. `FAV` = CI entirely above 0, `AVOID` = CI entirely below 0, `OPEN` = not enough evidence yet. It is shown in `results/families/<family>.md` and the web panel, and saved in `results/data/fit.csv`.
- When the evolver writes a new version of a general strategy, it records a snapshot in `market.favorites` (information only). It may also drop an `AVOID` track (into `market.avoid`, which the engine skips), timeframe or symbol, each a change that passed the evolver's gates (see EVOLUTION.md §4a).
- A strong favourite whose best settings differ from the general ones is the trigger for creating an **adjusted** strategy (EVOLUTION.md §4a).

### 3.2 `market`

```yaml
market:
  symbols: [EURUSD, GBPUSD, XAUUSD]
  timeframes: [M5, M15]        # trading timeframes: M1 M5 M15 M30 H1 H4 (one or many)
  context_timeframes: [H1, D1] # extra timeframes used by indicators (tf: …)
  favorites: []                # general only; snapshot written by the evolver, e.g. ["EURUSD@M15"]
  avoid: []                    # general only; symbol@timeframe tracks with proven negative results
```

A hand-made version may add a track to `avoid` (a **market drop**, owner 2026-10-15) only when its parent's own backfill rows (`results/data/backtests.csv`) show that track below 0 on 3Y, 5Y and 10Y, each with ≥ 100 trades and the 90% interval wholly below 0; the drop is the version's only change, listed in `lineage.changes` as `{path: market.avoid, from: [...], to: [...]}`. `tradelab validate` checks it (`strategy/drop.py`, codes `E_DROP_*`).

**Several timeframes at once.** Every combination of symbol × timeframe runs as its own **track**, in parallel and fully independently. For example, `EURUSD@M5` and `EURUSD@M15` each have their own positions, `max_per_day`, `one_position` and statistics. That's how the bot finds out which timeframe suits a strategy best, per symbol, without you creating separate files. (`timeframe: M5` still works as shorthand for a single timeframe.)

- Indicator lengths are in **bars**, so `ema 20` on M5 looks back 100 minutes and on M15 looks back 5 hours. Testing that difference is the point of running several timeframes.
- Anything that should mean the **same real time** on every timeframe uses a **duration**: `time_exit: "3h"`, `session.max_hold: "16h"`, `expire: "30m"`. Durations are strings with `m`, `h` or `d`. The `_bars` forms (`time_exit_bars`, `max_hold_bars`) still exist for bar-based logic.
- Times used in `time_is()`, `price_at` and `session_range` must fall on a bar close of **every** listed timeframe (`E_TF_TIME`). For example, `15:30` works on M5, M15 and M30 but not on H1.
- Per-timeframe tweaks go in `overrides` with a `@TF` key (§3.13).
- Each trade is stored with its `timeframe`, and every result is also broken down by timeframe. The **fit** table is per symbol × timeframe (§3.1a).

### 3.3 `session`

```yaml
session:
  timezone: Europe/London
  days: [mon, tue, wed, thu, fri]     # default: mon-fri (crypto may use all 7)
  entry_windows:                      # new entries only inside these windows
    - ["07:00", "10:00"]
  flatten:                            # optional. Omit, or `flatten: false`, to hold across days
    at: "16:00"                       # close everything at this time
    before_weekend: true              # close by Friday's `at`, or by market close if earlier
  max_hold: null                      # optional hard limit even when not flattening, e.g. "16h" (or max_hold_bars: N)
```

If `before_weekend: true` is set without `at`, positions are closed on the last bar that closes by Friday 16:45 New York (15 minutes before the FX week ends), or 15 minutes before the symbol's measured Friday close when it is earlier (`WEEK_CLOSE_NY` in src/tradelab/symbols.py, from results/DATA.md: tools audit A-07). A holiday's early close is not known in advance: on such a Friday a short track may still hold over the weekend.
A flatten time fires on the **last bar that closes at or before it**: `at: "16:45"` closes an M30 track at the 16:30 close and an H1 track at the 16:00 close, never at 17:00 when the market may already be shut. The validator warns (`W_FLATTEN_EARLY`) when `at` isn't a bar close on a timeframe.
`flatten` is **per strategy**: some strategies go flat every day, others hold overnight. A strategy that holds overnight must set `max_hold` or `before_weekend`, so that nothing is held forever.

### 3.4 `params`

```yaml
params:
  rr: 1.5
  buffer_atr: 0.1
  max_range_atr: 1.2
```

These are plain named numbers, strings or booleans. Anything the lab is allowed to tune **must** be a param.

### 3.5 `indicators`

```yaml
indicators:
  atr:    {fn: atr, length: 14}
  ema_h1: {fn: ema, source: close, length: 200, tf: H1}
  asia:   {fn: session_range, start: "00:00", end: "07:00"}
  hurst:  {fn: py.hurst, length: 100}     # from the python: block
```

- The key (`atr`, `asia`) is the name used in expressions.
- `tf:` computes the indicator on a context timeframe. Only **closed** higher-timeframe bars are used, so there's no lookahead.
- `tfs: [H4, H1, M15]` (TSF 1.1) computes it on several timeframes. Read each one as `name@H4`, `name@H1`; the plain `name` is the trading timeframe's value. Every timeframe must be in `market.timeframes` or `market.context_timeframes`.
- A lookback on a context value counts **its own** bars: `ema@H4[1]` is the H4 bar before the last closed one, and `atr_d[1]` (with `tf: D1`) is the day before. Put the lookback on the value itself: `(ema@H4 - close)[1]` is `E_EXPR`; write `ema@H4[1] - close[1]`.
- **Another symbol's bars** (2026-10-15: gold/silver, lead-lag, pairs): `symbol: XAGUSD` computes the indicator on that symbol's bars (`ag_ema: {fn: ema, length: 50, symbol: XAGUSD}`, with `tf:`/`tfs:` as usual); `close@XAGUSD` (also `open high low volume`) reads its bar on the trading timeframe. A value is that symbol's last bar closed by this bar's close; on the trading timeframe or a shorter one it is **unknown** when that bar closed before this bar opened (its market shut, a gap, no history yet), never an hour-old price. `close@XAGUSD[1]` is its own bar before. The backtest loads them with the same end, so the holdout stays sealed. A python indicator and `short: {mirror_of: long}` can't use them. **The Trader has no feed of other symbols yet** (its tracks stay NOT_EVALUATED; validate warns `W_OTHER_SYMBOL`): it comes once such a rule proves out.
- `fn: model` (machine-learning scores) is **reserved**: the validator rejects it with `E_NOT_SUPPORTED` until it is built.
- Indicators with several outputs are read with a dot: `asia.high`, `bb.upper`, `adx.plus_di`.

**Built-in library (v1.0)**

| fn | Arguments (defaults) | Outputs |
|---|---|---|
| `sma`, `ema`, `wma` | `source=close`, `length` | value |
| `rsi` | `source=close`, `length=14` | value |
| `atr` | `length=14` | value |
| `adx` | `length=14` | `adx`, `plus_di`, `minus_di` |
| `macd` | `fast=12`, `slow=26`, `signal=9` | `line`, `signal`, `hist` |
| `stoch` | `k=14`, `d=3`, `smooth=3` | `k`, `d` |
| `stc` | `length=12`, `fast=26`, `slow=50`, `factor=0.5` | `value` (Schaff Trend Cycle, 0–100; the usual floor 25, ceiling 75) |
| `bbands` | `length=20`, `mult=2.0` | `upper`, `mid`, `lower`, `width` |
| `keltner` | `length=20`, `mult=1.5` | `upper`, `mid`, `lower` |
| `donchian` | `length=20` | `upper`, `lower`, `mid` |
| `supertrend` | `length=10`, `mult=3.0` | `line`, `dir` (+1/−1) |
| `squeeze` | `bb_length=20`, `bb_mult=2.0`, `kc_length=20`, `kc_mult=1.5` | `on` (bool), `fired` (bool, first bar after a squeeze ends), `bars_on` |
| `vwap` | `anchor="00:00"` (session time), `bands=[1,2]` | `value`, `upper1`, `lower1`, `upper2`, `lower2` |
| `session_range` | `start`, `end` **or** `minutes` | `high`, `low`, `mid`, `size`, `open`, `close`, `complete` (bool), `just_completed` (bool, true only on the bar that completes it) |
| `prev_day` | `rollover` (default: the symbol's trading day, 17:00 New York for FX/CFDs, UTC midnight for crypto) | `open`, `high`, `low`, `close`, `mid`, `range` |
| `price_at` | `time`, `day_offset=0` (in trading days: only days that had a bar closing at `time` count, so −1 on Monday = Friday), `field=close` | value (NaN until that time has passed) |
| `tod_mean` | `source=volume`, `days=20` | value: the mean of `source` at this bar's time of day over the last `days` earlier days (today not in it; NaN until that many). Quiet volume for the hour: `volume < 0.6 * tvol`. Set `requirements.history_bars` to hold the days (e.g. `{M15: 2400}` for 20 days) |
| `sentiment` | `field=fear_greed` (CNN's Fear & Greed Index 0–100, below 25 extreme fear; or one of its indicators' raw values: `sp500`, `sp500_ma125`, `strength`, `breadth`, `put_call`, `vix`, `vix_ma50`, `safe_haven`, `junk_spread`; or `crypto`, the crypto Fear & Greed Index), `lag=1`, `max_age=5` (days) | value: the crowd's mood as of this bar's close, from results/data/sentiment.csv (below) |
| `vix` | `field=vix` (Cboe's VIX, the S&P 500's 30-day implied volatility, from 1990; or `vix3m` its 3-month term, `vxn` Nasdaq-100, `gvz` gold, `ovx` crude oil, these four from 2009), `lag=1`, `max_age=5` (days) | value: the index's daily close as of this bar's close, from results/data/vix.csv (below) |
| `stdev`, `zscore`, `roc` | `source=close`, `length` | value |
| `highest`, `lowest` | `source`, `length` | value (also available as functions) |
| `aroon` | `length=25` | `up`, `down` (0–100: 100 × (length − bars since the highest high / lowest low of the last length + 1 bars) / length), `osc` (up − down) |
| `willr` | `length=14` | value: Williams %R, 0 at the top of the last length bars' range, −100 at its bottom (−50 when flat) |
| `vortex` | `length=14` | `plus`, `minus` (+VI / −VI: the sum of \|high − the previous low\| (\|low − the previous high\|) over the sum of true ranges) |
| `chop` | `length=14` (≥ 2) | value: the Choppiness Index, 100 × log10(sum true range / (highest high − lowest low)) / log10(length): near 100 a range, near 0 a trend (the usual lines 61.8 / 38.2); unknown when flat |
| `kama` | `source=close`, `length=10`, `fast=2`, `slow=30` | `value` (Kaufman's adaptive moving average), `er` (its efficiency ratio 0–1: the net move over the path walked) |
| `pgo` | `length=14` | value: the Pretty Good Oscillator, (close − SMA) / EMA(ATR), both over length (the published rule: long above +3, short below −3) |
| `sr_levels` | `left=5`, `right=5` (swing pivot bars each side), `lookback=300`, `tol_atr=0.25`, `min_touches=1`, `atr_length=14` | `support`, `resistance` (the nearest level below / above the close), `support_touches`, `resistance_touches`, `support_age`, `resistance_age` (bars since the level's first pivot), `count` |
| `structure` | `swing=5` (swing pivot bars each side) | `dir` (+1/−1: the direction of the last break of structure), `bos` (+1/−1 on the bar that breaks, else 0), `bars` (since `dir` turned), `swing` (+1 higher highs and lows, −1 lower, 0 mixed), `last_high`, `last_low` |
| `shape` | `centroid` (a list: the last N closes as (close − the current close) / ATR, oldest first, the last one 0), `atr_length=14`, `clip=8.0` | value: the distance of the last N closes, measured the same way and clipped to ±clip, from `centroid` (Euclidean, over the points before the current close). A discovered formation's detection is `shape <= $radius` (formations/discover.py writes both; the scan's own numbers) |
| `td` | `lookback=4`, `setup=9`, `countdown=13`, `cd_lookback=2` | DeMark's TD Sequential: `buy_setup` / `sell_setup` (closes in a row below / above the close `lookback` bars earlier, 0 when broken), `setup` (the same signed: + sell, − buy), `buy_countdown` / `sell_countdown` (from the bar a setup reaches `setup`: closes at or below the low (above the high) `cd_lookback` bars earlier, not in a row, up to `countdown`, 0 the bar after; a new same-side setup restarts it, a completed opposite one cancels it). A 9 buy setup: `td.buy_setup == 9`; a 13: `td.buy_countdown == 13` |

**Levels and market structure** (2026-10-06, PLAN.md direction 1): both read swing pivots (a high above the `left` bars before it and not below the `right` bars after it), known only `right` bars later. `sr_levels` groups the pivots (highs and lows alike) born in the last `lookback` bars into zones: a price gap over `tol_atr` × the simple-average true range splits them, a zone wider than twice that is split at its largest gap. Each zone is a level: its price the mean of its pivots, its touches their number. Below the close it is support, above it resistance, so a broken level changes role by itself; a level exactly at the close is neither. `structure`'s trend is the direction of the last close beyond a swing point (each swing point breaks once); the small and the big trend are the same detector on different timeframes: `trend: {fn: structure, swing: 3, tfs: [M15, H4, D1]}` → `trend.dir@H4`. Both are exactly mirror-symmetric, and both have a finite memory: after their warm-up (`lookback + left + atr_length` bars, and 40 × `swing`), a value doesn't depend on where the data starts.

**The crowd's mood** (`sentiment`, 2026-10-13, K-mass-003): the Lab reads CNN's and the crypto Fear & Greed Index once a day into `results/data/sentiment.csv` (research/sentiment.py; CNN's from 2021, its indicators' raw values only for the last year, the crypto one from 2018). **Point in time:** a day's reading counts only from `lag` days after that day's 00:00 UTC (lag 1 = the next UTC midnight, after the US close; never less), so a bar closing at 17:00 New York reads the previous US day's index. With no reading in the last `max_age` days (no file, before the history, a gap) the value is unknown (NaN, a condition on it false). `fear: {fn: sentiment}` → `fear < 25`. **The Trader's image has no results/**, so there it is always unknown and a rule on it never opens a trade: it tests in the Lab only, and the validator says so (`W_LIVE_DATA`). The PC helper runs a backtest of such a file only when its copy of the CSV is the VPS's (research/remote.py `files_of`).

**The volatility indexes** (`vix`, 2026-10-28, I-029: the one data source outside the broker the owner allowed): the Lab reads Cboe's own daily history files (VIX, VIX3M, VXN, GVZ, OVX; FRED's VIXCLS when Cboe's VIX file fails) once a day into `results/data/vix.csv` (research/vix.py), the daily close only. **Point in time** like `sentiment`: a day's close counts from `lag` days after that day's 00:00 UTC (lag 1 = the next UTC midnight, after the 16:15 New York close), so Monday's bars read Friday's close; no close within `max_age` days = unknown. `vol: {fn: vix}` → `vol > 25` (risk off); `{fn: vix, field: vix3m}` with the VIX for the term structure (`vix > vix3m`: backwardation, stress). Lab only like `sentiment` (`W_LIVE_DATA`), and the PC helper runs such a file only on the VPS's copy of the CSV.

Time-based indicators (`session_range`, `vwap`, `prev_day`, `price_at`) read their times in `session.timezone`. Add `timezone:` to use a different one, e.g. `{fn: prev_day, rollover: "17:00", timezone: America/New_York}` for the FX daily candle. **Daily bars and "yesterday"** follow the symbol's trading day (`trading_day:` in [control/symbols.yaml](../control/symbols.yaml)): `tf: D1` / `H4` bars and a `prev_day` without `rollover` use it, so the Sunday-evening open belongs to Monday and never becomes a short day of its own. An explicit midnight `rollover` brings that short Sunday "day" back.

**Conventions** (checked against TA-Lib by `tests/unit/test_indicator_reference.py`; equal to 1e-8 after the warm-up):
- RSI, ATR and ADX use Wilder's smoothing (alpha = 1/length), seeded with the simple average of the first `length` values; EMA uses alpha = 2/(length + 1), seeded the same way.
- The first ~10 × length bars are warm-up. Our ATR and ADX start one bar earlier than TA-Lib (bar 0's true range is high − low) and our MACD line starts at bar `slow − 1`, so early values differ by 1–3%. Give a strategy enough history (`requirements.history_bars`) that decisions fall after the warm-up.
- Standard deviation (`stdev`, `bbands`, `zscore`) is the population one (ddof 0), as Bollinger and TA-Lib use it.
- Keltner = EMA(close) ± mult × Wilder ATR (the TradingView convention); supertrend follows TradingView's band rules.
- `highest` / `lowest` include the current bar: compare with `highest(high, 20)[1]` for a breakout.
- `aroon`, `willr`, `vortex` and `kama` (with `kama.er`) equal TA-Lib's from their first value, no warm-up difference (2026-10-22, T-153); `chop` and `pgo` (not in TA-Lib) are tested on worked examples in `tests/unit/test_strategy_engine.py`.

### 3.6 Expressions and conditions

Filters, triggers and exit rules are **conditions**. A condition is either an expression string:

```yaml
trigger: cross_above(close, asia.high + $buffer_atr * atr) and close > ema_h1
```

or a tree (same meaning; easier for the lab to add or remove pieces):

```yaml
trigger:
  all:
    - cross_above(close, asia.high + $buffer_atr * atr)
    - close > ema_h1
    - any: [adx.adx > 20, squeeze.fired]
    - not: time_in("09:55", "10:00")
```

> **YAML quoting rule:** inside inline `{ … }` or `[ … ]` blocks, put the expression in quotes if it contains `,` `[` `]` `{` `}` or `: `.
> For example: `{name: x, when: "close[1] > highest(high, 5)"}`. On its own line (block style), quotes are optional. `tradelab validate` reports `E_SCHEMA` if you forget.

**Values:** `open high low close volume spread`, indicator names and outputs, `name@TF`, another symbol's `close@XAGUSD` (§3.5), states, `$params`, numbers, `true`/`false`, and `long` / `short` / `none` (+1 / −1 / 0, for states).
**Operators:** `+ - * /`, `< <= > >= == !=`, `and or not`, parentheses, and `x[n]` lookback.

**One number type.** Every value is a 64-bit float; a condition is 1 (true), 0 (false) or *unknown* (not enough history, missing data). Logic is three-valued: `not unknown` stays unknown, and only a true condition opens or closes anything. Dividing by zero gives unknown, not an error. This removes a whole class of bugs (the partner's `numpy.bool_ is True` rule that never fired).

**Functions**

| Function | Meaning |
|---|---|
| `cross_above(a, b)` / `cross_below(a, b)` | `a` crossed `b` on the last closed bar |
| `highest(x, n)` / `lowest(x, n)` | Max/min of the last `n` bars |
| `rising(x, n)` / `falling(x, n)` | `x` strictly rising/falling for `n` bars |
| `bars_since(cond)` | Bars since `cond` was last true |
| `mean(x, n)` / `stdev(x, n)` / `zscore(x, n)` | Mean, SD and z-score of any expression over the last `n` bars, as the `sma`/`stdev`/`zscore` indicators (z = 0 where the SD is 0): `zscore(close / close@XAGUSD, 100) < -2` |
| `between(x, lo, hi)` | `lo <= x <= hi` |
| `abs min max round` | Math |
| `time_in("HH:MM","HH:MM")` | Bar close time inside the window |
| `time_is("HH:MM")` | Bar close time equals this (e.g. the 15:30 bar) |
| `weekday_in(mon, fri)` | Day filter |
| `day_of_month()` | 1–31: the local date of the bar close (in `session.timezone`), e.g. `day_of_month() == 5` |
| `hour_of_day()` | 0–24: the local time of day of the bar close in hours (`14.5` = 14:30), e.g. `hour_of_day() >= 14` |
| `day_of_week()` | 0 (Monday) – 6 (Sunday): the local weekday of the bar close, e.g. `day_of_week() <= 2` |
| `month_of_year()` | 1–12: the local month of the bar close, e.g. `month_of_year() == 1` (January), `between(month_of_year(), 11, 12)` |
| `trading_days_to_month_end()` | Weekdays left in the month after today: `0` on the month's last weekday (holidays aren't known) |
| `nth_weekday(n, day)` | True on the n-th such weekday of the month (n = 1…5, or −1 for the last), e.g. `nth_weekday(3, fri)` = monthly option expiry |
| `minutes_to(K)` / `minutes_since(K)` | Minutes from the bar close to the next / since the last event of kind `K` in the event calendar (docs/EVENTS.md: `FOMC`, `CPI`, `NFP`, `ECB`, `US_HOLIDAY`, `OPEX` …; `0` at the event itself), e.g. `minutes_to(FOMC) > 240` (stand aside the last 4 hours before the decision), `minutes_since(CPI) < 30`. **Unknown** where the calendar holds no event of that kind in the bar's year, the event's year or a year between (a release not entered yet is never "far away") |
| `event(K)` | True on the local day of an event of kind `K`, in the event's own zone (New York for the US kinds): `not event(US_HOLIDAY)`, `event(OPEX)`; unknown in a year the calendar doesn't cover for `K`. The kind may be quoted (`"FOMC"`) or a text `$param` |
| `pips(n)`, `points(n)`, `pct(n)` | Symbol-aware price distances (`pct(0.5)` = 0.5% of price) |
| `position` | `1` long, `-1` short, `0` flat (this variant, this symbol) |
| `trades_today` | Entries today by this variant on this symbol |
| `entry_price`, `bars_in_trade`, `open_r` | Only inside `close` rules |

Anything else (attribute access, imports, loops) is rejected at load time. The expression compiler only allows these names.

### 3.7 `filters`

```yaml
filters:                         # ALL must be true for any entry
  - asia.complete
  - asia.size < $max_range_atr * atr_d
  - spread < 0.1 * asia.size
```

Filters can also be given per side: `filters: {both: [...], long: [...], short: [...]}`.
When a trigger fires but a filter blocks it, the decision is **journaled** with code `F_<index>` (or the filter's `name:` if given). The lab uses these records to test whether a filter helps.

```yaml
filters:
  - {name: range_not_huge, when: asia.size < $max_range_atr * atr_d}
```

### 3.8 `open`: entries

```yaml
open:
  long:
    trigger: cross_above(close, asia.high + $buffer_atr * atr)
    order:
      type: market               # market | stop | limit
      price: null                # expression for stop/limit orders
      expire_bars: 3             # pending orders only
      # a limit at the signal price instead (no price:): offset_ticks: 1, wait_bars: 3, then: market | skip
  short:
    trigger: cross_below(close, asia.low - $buffer_atr * atr)
    order: {type: market}
  max_per_day: 1                 # entries per track (symbol × timeframe) per day, both sides combined
  one_position: true             # no new entry while this variant holds this symbol
  allow_reverse: false           # true: an opposite trigger closes and reverses
```

**Stop and limit entries** (`type: stop | limit`) are read once for the backtester and the Trader (`strategy/orders.py`, I-010): the price is the expression's value at the signal bar's close (a long's is an ask price, a short's a bid price); the order waits `expire_bars` bars after the signal bar, and a new signal on the same side replaces it. The **backtester** fills it inside a later bar (the first M1 minute that reaches it; at the open when the bar gaps through). The **Trader** places it at the broker with the stop and target attached and the broker's own expiry a bar later as a safety net; it counts the bars at each bar close and cancels at none left (`EXPIRED`), a replaced one is `REPLACED`, one gone at the broker without a fill `ORDER_GONE`; a fill (seen in the next poll) becomes a tracked position managed from the bar it filled in, its bars held counted from the signal bar, and the day's entry count rises at the fill. A price the market has already reached trades at market at once (the backtester: at the next bar's open). A waiting entry's risk counts as open risk and as a position in the safety limits. When a bundle no longer has the entry's track (its family removed or paused), the Trader cancels it at once (`CANCELLED`). **The stop and target are the levels the strategy computed at the signal bar** (`stop_loss: {atr: 2}` = 2 ATR from that bar's close), in both the backtester and the Trader, not offsets from the order's price: an entry far from the close gets a wide stop, and the lots are sized on the distance from the order's price to that stop, so the money risk stays 1R. Write the stop accordingly. Not on mirrored sides (`E_NOT_SUPPORTED`).

**A limit at the signal price** (the Execution Lab, T-158: pay less than a market order for the same signal): `order: {type: limit, offset_ticks: 1, wait_bars: 3, then: market}`, no `price:`. The limit sits `offset_ticks` ticks (the symbol's point; 0 allowed) better than what a market order would pay at the signal bar's close: the ask (close + that bar's spread) for a long, the bid for a short. The backtester (`backtest/fills.py` `passive_fill`) fills it only when a later M1 minute trades **through** the price (a long's when the ask goes below it, a short's when the bid goes above it; a touch is no fill, the queue ahead takes it), at the limit's price with no slippage, never better, even when a bar gaps through it. It waits `wait_bars` bars after the signal bar (≥ 1), then `then: market` sends a market order at the next bar's open (market slippage, the usual already-past-the-stop skip), `then: skip` (the default) drops the signal, counted `MISSED`. A new signal on the same side replaces it. The summary's `passive` counts `{filled, to_market, missed}`. `offset_ticks` and `wait_bars` take a `$param`. **Backtested only:** the Trader refuses the track (`E_NOT_SUPPORTED`) until it places these orders (T-160), and `tradelab validate` says so in a note (`N_PASSIVE_LIMIT`); not with `expire_bars:` or `price:`; the inverse of the strategy keeps it a limit at the signal price.

Omit `long` or `short` for a one-sided strategy. `short: {mirror_of: long}` (TSF 1.1) makes the short side the exact mirror image of the long side: it runs the long rules on prices mirrored around a reference (up-moves become down-moves), and maps the stop and target back.

**Stages** (TSF 1.1): instead of one `trigger`, an entry can be a list of named stages. They run in order, and the **first one that fails is the journaled reason** (`rejected_at: timing`), so a funnel shows exactly where signals die. The first stage arms the decision: nothing is recorded on bars where it fails.

```yaml
open:
  long:
    stages:
      - {name: bias, when: bias == long}                     # a plain condition
      - name: setup                                          # any / all of named sub-conditions
        any:
          - {name: pullback, when: "rsi < 40 and close > ema@H1"}
          - {name: breakout, when: "close > highest(high, 20)[1]"}
      - name: quality                                        # a score: points -> grades
        score:
          - {when: "rsi@H1 > 80", points: -5}
          - {when: rsi > 50, points: 2, elif: {when: rsi > 40, points: 1}, else: -1}
          - {when: spread < 0.5 * atr, points: 1}
        grades: {EXCELLENT: 4, GOOD: 2, MODERATE: 0}         # below the lowest grade -> fails
        require: MODERATE                                    # default: the lowest grade
        reject_when: spread > atr                            # fails regardless of points
      - name: timing
        score:
          - {when: close > open, points: 2}
        grades: {READY: 2, DEVELOPING: 1}
        require: "READY or (DEVELOPING and quality >= GOOD)"
  short: {mirror_of: long}
```

In `require`, a grade on its own means "that stage reached it"; in a comparison, a stage name is its points and a grade is its threshold. Grade names are unique across stages. Filters still run first, before the stages.

### 3.9 `close`: exits

```yaml
close:
  stop_loss:                     # REQUIRED. Always sent to the broker's server.
    price: {long: asia.mid, short: asia.mid}
    # or: atr: 1.5               distance = 1.5 × atr from entry
    # or: pips: 20 | pct: 0.5
    min_atr: 0.3                 # optional floor/ceiling on stop distance (in ATR)
    max_atr: 3.0
  take_profit:                   # optional
    r: $rr                       # multiple of the initial risk
    # or: price: vwap.value | atr: 2.0
  break_even:                    # optional
    at_r: 1.0
    lock_r: 0.05                 # move the stop to entry + 0.05R
  trailing:                      # optional; the stop only moves in the trade's favour
    type: atr                    # atr | price | percent
    mult: 2.0                    # for atr
    # value: st.line             for type: price
    activate_r: 1.0              # start trailing once +1R
  exit_when:                     # optional signal exits, per side
    long:  cross_below(close, ema20)
    short: cross_above(close, ema20)
  time_exit: "3h"                # optional: close after this long (or time_exit_bars: N)
  manage:                        # TSF 1.1, optional: rules that move the stop or the target
    - {name: lock, when: open_r >= 1.5, set_sl: {r: 1.0}}                    # stop to entry + 1R
    - {name: trail, when: open_r >= 1.5, set_sl: {atr: 1.5, from: price}}
    - {name: weakening, when: "rsi < 50", set_tp: {atr: 0.5, from: price}, only: tighten}
```

**Invariants the engine enforces, whatever a rule asks** (the partner's finding #3: a "take profit" that closed losing trades):
- a stop only tightens, and stays on the safe side of the current price;
- a target stays ahead of the price and on the **profit** side of the entry (a rule may opt out with `allow_loss_side: true`);
- `only: tighten` / `only: extend` restrict which way a target may move;
- several stop candidates on one bar (break-even, trailing, rules): the most protective valid one wins.
- `close:` takes only the keys above (and `time_exit`, `time_exit_bars`, `manage`); `tradelab validate` refuses any other (`E_SCHEMA`: a `breakeven:` or `exit:` the engine never reads would make the backtest run another strategy; the intake renames those two and `target:` on import).

Rules:

- `price:` expressions for `stop_loss` and `take_profit` are evaluated **once, on the signal bar**. Add `update: each_bar` to re-evaluate them on every closed bar and move the order on the server. A stop-loss only ever moves in the trade's favour.
- If `stop_loss` evaluates to a price on the wrong side of the entry, or outside `min_atr`/`max_atr`, the entry is **skipped** with code `SL_INVALID`.
- The stop-loss and take-profit are placed on the broker's server, so they work while the PC sleeps. Break-even, trailing and signal exits are managed by the bot.
- The exit reason is always recorded: `SL TP BE TRAIL SIGNAL TIME FLATTEN OFFLINE_SL OFFLINE_TP MANUAL KILL`.

### 3.10 `risk` (optional)

```yaml
risk:
  size: default                  # default = control/bot.yaml risk; or {money: 100} | {percent: 0.5} | {lots: 0.01}
  max_open: 3                    # this variant, all symbols
  daily_loss_limit_r: -3         # this variant stops for the day after -3R (live only, see below)
  cooldown_bars_after_loss: 0
```

**No loss limit in backtests** (owner, 2026-10-02): the backtester never applies `daily_loss_limit_r` or any other loss limit. It measures the strategy's raw edge, every trade it would take; a limit that skips trades after losses would make results depend on the order of losses and hide how bad the bad days are. Loss limits belong to the Trader's live safety (`control/safety.yaml`).

### 3.11 `evolution` (optional)

This is what the lab may change. **If it is missing, the strategy is frozen**: it is still analysed and reported, but never mutated.

```yaml
evolution:
  tune:                          # only these params may change, only inside these bounds
    rr:            {min: 1.0, max: 3.0, step: 0.25}
    buffer_atr:    {min: 0.0, max: 0.3, step: 0.05}
    range_minutes: {choices: [5, 15, 30]}
  optional_filters:              # filters the lab may switch ON if the data supports it
    - {name: trend_h1, when: "close > ema_h1", side: long}
    - {name: trend_h1_s, when: "close < ema_h1", side: short}
    - {name: adx_min, when: "adx.adx > $adx_min"}
  max_changes_per_version: 2     # keeps every change attributable
  objective: expectancy_r        # expectancy_r | profit_factor | sharpe_r
```

Optional filters are evaluated even while they are off, and the result is recorded in the trade `context`. That way the lab knows *exactly* how the filter would have changed past results before switching it on.

**What each parameter is and how far it may move (TSF 1.2, `strategy/params.py`).** Set `tsf: "1.2"` to use these:

```yaml
evolution:
  tune:
    sl_atr:    {role: stop}                                # a role alone: the default range around its value
    tp_atr:    {role: target, min: 1.0, max: 4.0, step: 0.5}
    channel:   {role: entry, choices: [10, 20, 55]}
  fixed: [ema_len]                                         # never tuned
  constraints: ["tp_atr > sl_atr", "ema_fast < ema_slow"]  # params, numbers, + - * /, comparisons
```

- **Roles:** `stop | target | entry | filter | exit | time`. Without `role:` the role is inferred from where `$name` is used: `close.stop_loss` → stop, `close.take_profit` → target, the rest of `close` → exit, `session` → time, `filters` and optional filters → filter, `open`, `indicators`, `states` → entry (a param used in several places: the first of stop, target, exit, time, filter, entry). `overrides` count as the section they override. So every file has roles, the hash-locked ones too.
- **Default ranges:** a stop or target param the `tune` block leaves out (and `fixed` doesn't name), and any entry written as a role alone, gets a range around its value: ±50% in 4 round steps each way (1, 2, 2.5 or 5 × 10ⁿ; a whole number keeps whole steps; never ≤ 0): `sl_atr: 2.0` → 1.0 .. 3.0 step 0.25. The numbers are `tune_defaults` in control/evolution.yaml. Only files with an `evolution:` block; without one the strategy stays frozen.
- **Constraints** must hold for the file's own values (`E_CONSTRAINT`); the evolver never makes a variant that breaks one.
- `tradelab strategy params family@vN` prints every param with its value, role, range (declared or default) and the constraints.
- A stop or target distance written as a bare number (`stop_loss: {atr: 2.0}`) can't be evolved: `W_STOP_NOT_TUNABLE`. Write it as a param.

### 3.12 `learn` (optional)

```yaml
learn:
  context:                       # extra values saved with every decision and trade
    range_atr: asia.size / atr_d
    dist_ema_h1_atr: (close - ema_h1) / atr
```

All indicator values, spread, weekday, hour, and the volatility/trend regime are recorded automatically. `learn.context` adds derived values that you think might matter.

### 3.13 `overrides` (optional)

```yaml
overrides:
  XAUUSD:
    params: {max_range_atr: 1.5}
    session: {entry_windows: [["07:00", "11:00"]]}
  BTCUSD:
    session: {days: [mon, tue, wed, thu, fri, sat, sun]}
  "@H1":                             # every symbol, H1 track only
    params: {rr: 2.5}
  "XAUUSD@M5":                       # one symbol on one timeframe
    close: {stop_loss: {min_atr: 1.0}}
```

Keys are `SYMBOL`, `@TF` or `SYMBOL@TF`. They are applied from least to most specific: base → `@TF` → `SYMBOL` → `SYMBOL@TF`. Any of `params`, `session`, `indicators`, `filters`, `close` and `risk` can be overridden. The override is deep-merged on top of the base file for the matching tracks only. `open` and `evolution` can't be overridden, so a family keeps one idea and one search space.

### 3.14 `python` (optional)

Strategies may contain normal Python code. They are shared between **trusted people** and **reviewed before use** (§5), which keeps the format simple and powerful.

```yaml
python: |
  import numpy as np

  @indicator(outputs=["value"])
  def hurst(df, length=100):
      ...                           # df: closed bars as numpy float64 arrays: df["close"], df.high ... (no pandas)
      return series

  @condition
  def calm_market(ctx) -> bool:     # ctx: read-only access to values, same names as expressions
      return ctx["atr"] < ctx["atr"][20] * 0.8

  def on_bar(ctx):                  # OPTIONAL full hook for logic that YAML can't express
      if ctx.position == 0 and my_pattern(ctx):
          return ctx.open_long(sl=ctx["low"] - ctx["atr"], tp_r=2)   # returns a Signal
      return None
```

- Use them as `fn: py.hurst` in `indicators`, and as `py.calm_market()` in any condition.
- If `on_bar` is defined, it runs **in addition to** `open` triggers, or instead of them if `open` is omitted.
- A `@indicator` returns one array, or a dict / tuple for several `outputs`, each the length of `df`.
- `tradelab validate` compiles the block but **never runs it** unless you pass `--run-python` after reviewing the code; for such a file the synthetic run, the mirror test and the examples are skipped until then.
- Code **emits Signals only**. It never talks to the broker. Sizing, orders, stop-loss, take-profit, trailing and flatten are always handled by the trader layer, and a stop-loss is still required on every signal. A bug in strategy code can therefore cause a bad signal, but it can't break position management.
- Any library installed in the bot image can be imported. A call that takes longer than 1 s is logged as a warning (`W-SLOWPY`), and an exception skips that bar for that variant and is logged (`E-PY`). The bot keeps running.
- The evolver **never** writes or changes Python code. Code changes come from people or the Executor, as a new version, through a reviewed commit or PR.

### 3.15 TSF 1.1 blocks (optional)

```yaml
tsf: "1.1"

states:                                   # named values, computed in order, usable everywhere after
  bias:                                   # a side state: +1 long, -1 short, 0 none (both or neither true)
    long:  close > ema@H4 and ema@H1 > ema@H4
    short: close < ema@H4 and ema@H1 < ema@H4
  range_atr: {value: asia.size / atr_d}   # a named number

evaluation: {entries: on_bar_close, manage: on_bar_close}
# the only mode built. Intrabar evaluation (every: "30s") is rejected with E_NOT_SUPPORTED: it can't
# match bar backtests, and evaluating the forming bar created the partner's fake signals (finding #1)

rounding:
  take_profit: away_from_entry            # default: rounding can only make R:R bigger, never 1.4999
  stop_loss: nearest_tick                 # default; or away_from_entry / toward_entry
  rr_tolerance: 1e-9                      # comparisons of R:R use this tolerance

requirements:
  history_bars: {M15: 300, H4: 60}        # fewer bars -> the track is NOT evaluated (recorded as such,
                                          # never as a silent "no signal")
  ticks: false                            # true is E_NOT_SUPPORTED: M1 bars are the finest data kept

shadow: [static_bracket, no_manage]       # also record (backtester + journal) what the untouched first bracket, and the trade
                                          # without management, would have made (from M1 bars)

examples:                                 # golden tests: run by `tradelab validate`
  - name: against_the_bias
    given: {close: 1.0, ema: {M15: 1.05, H1: 1.2}}          # values at the last bar; a list = history,
    expect: {long: {rejected_at: bias}}                      #   newest first: close: [1.3, 1.2]
  - name: textbook
    given: {close: 1.3, open: 1.2, rsi: 55, "rsi@H1": 60, ema: {M15: 1.0, H1: 1.1}, time: "09:30"}
    expect: {long: signal}
```

- `given` names are the expression names (`rsi`, `asia.high`, `ema@H1` or `ema: {H1: …}`); anything not given is unknown. `time:` / `weekday:` feed `time_in()` and friends; `date: "2026-09-30"` feeds the calendar functions (and sets the weekday); with `time:` it is also the bar close the event functions read (in `session.timezone`), without a date they are unknown.
- `expect` per side is `signal` or `{rejected_at: <trigger | filter | stage>}`. A `mirror_of` short side is tested through its long side.
- **Mirror test.** For every two-sided strategy, the validator runs long and short on synthetic bars and on the same bars mirrored. Long decisions on one must equal short decisions on the other. A difference is a warning (`W_ASYMMETRIC`: one side has a rule the other lacks, fine if intended); for `mirror_of` it's an error (`E_MIRROR`: the engine itself isn't symmetric). Floating-point ties may flip 0.5% of all decisions, but signals are also counted on their own (at most one tie, or 0.5% of the signals), so an asymmetry can't hide among many rejections.
- `legs:` (multi-leg / portfolio strategies) is **reserved**: `E_NOT_SUPPORTED` until it is built.

---

## 4. Versions and immutability

- File path: `strategies/<meta.id>/v<meta.version>.tsf.yaml`. Identity: `<id>@v<version>`, e.g. `london_breakout@v3`.
- When a version is first loaded, its sha256 is saved in `variants`. **If an existing version file is changed afterwards, the bot refuses to run it** and tells you to save it as a new version (`tradelab fork`). This protects the link between results and the exact rules that produced them.
- `v1` (the original) is never written by the bot. v2+ from the lab carry `meta.lineage.changes`, which explain *what*, *why* and *with which evidence*. See [EVOLUTION.md](EVOLUTION.md).

## 5. Sharing a strategy

1. Send the one `.tsf.yaml` file. Any version works; it's self-contained, including any code.
2. The receiver drops it into `strategies/_inbox/`. **The bot never loads anything from `_inbox/`.**
3. `tradelab validate strategies/_inbox/x.tsf.yaml` checks the schema, compiles the expressions, checks the symbol map, and runs a short backtest. It also prints the `python:` block for review.
4. **Review = approval.** `tradelab import strategies/_inbox/x.tsf.yaml` moves it to `strategies/<id>/` (as the next free version with `origin: fork` if the family already exists). Commit it, ideally as a PR so the Executor can pre-review the code and you can merge it. Once it's committed to `main`, the bot picks it up.

## 6. Validation errors (examples)

| Code | Meaning |
|---|---|
| `E_SCHEMA` | Missing or unknown key, or a wrong type |
| `E_EXPR` | Expression doesn't compile, or uses an unknown name or function |
| `E_NO_SL` | `close.stop_loss` is missing |
| `E_TUNE_NOT_PARAM` | `evolution.tune` or `evolution.fixed` names something that isn't in `params` |
| `E_CONSTRAINT` | An `evolution.constraints` entry can't be read, names an unknown param, or doesn't hold for the file's values |
| `E_HOLD_FOREVER` | No `flatten`, no `max_hold` and no `before_weekend` |
| `E_TF_TIME` | A time used by `time_is()`, `price_at` or `session_range` never falls on a bar close of one of the `timeframes` (e.g. `time_is("15:30")` on H1) |
| `E_TF_ORDER` | A timeframe in `context_timeframes` used with `tf:` is smaller than a trading timeframe |
| `E_SYMBOL_MAP` | A symbol isn't mapped for the current broker |
| `E_HASH_CHANGED` | An already-used version file was edited |
| `E_SCOPE` | `meta.scope` is missing, or the `[GENERAL]`/`[ADJUSTED: …]` description line doesn't match it |
| `E_SCOPE_SYMBOLS` | An adjusted strategy lists a symbol that isn't in `scope.adjusted_for.symbols`, or its id isn't `<base>_<tag>` |
| `E_PY_SYNTAX` | The `python:` block doesn't compile, or `@indicator`/`@condition` signatures are wrong |
| `E_NOT_SUPPORTED` | A reserved or not-yet-built feature: `legs:`, `fn: model`, intrabar `evaluation`, `requirements.ticks` |
| `E_EXAMPLE` | One of the file's `examples` gave a different result |
| `E_MIRROR` | A `mirror_of` strategy isn't symmetric on mirrored prices (an engine bug) |
| `E_RUNTIME` | The synthetic run crashed |
| `W_ASYMMETRIC` | Warning: long and short decide differently on mirrored prices |
| `W_TUNE_DEFAULT` | Warning: a param's current value is outside its `tune` range |
| `W_STOP_NOT_TUNABLE` | Warning: a stop or target distance is a bare number, not a param, so the evolver can't move it |
| `W_FLATTEN_EARLY` | Warning: `flatten.at` isn't a bar close on a timeframe, so positions close at the bar close before it |
| `W_OTHER_SYMBOL` | Warning: the file reads another symbol's bars (`close@XAGUSD`, `symbol:`), which the Trader doesn't have yet: the rule tests in the Lab but never trades |
| `W_LIVE_DATA` | Warning: an indicator reads a Lab-only file (`sentiment`: results/data/sentiment.csv; `vix`: results/data/vix.csv), which the Trader doesn't have: the rule tests in the Lab but never trades yet |
| `W_PRICE_CONSTANT` | Warning: a `stop_loss` or `take_profit` `price:` is a plain number (or a param holding one): the engine reads it as a fixed price level, not a distance; write `pips:`, `atr:` or `pct:`. The intake and the draft check refuse it |
| `N_PYTHON` | Note: the `python:` block wasn't run (use `--run-python` after reviewing it) |

`tradelab validate` (no arguments = the whole `strategies/` library; `strategies/_inbox/` only when named) prints every issue with its path; `--json` for tools, `--broker icmarkets` to require the symbols to be mapped at that broker. `E_HASH_CHANGED` needs the traded-versions registry, which comes with the journal (README Phase 1 step 5).

---

## 7. Complete example

```yaml
tsf: "1.0"

meta:
  id: london_breakout
  version: 1
  name: London Asian-Range Breakout
  author: jacek
  created: 2026-09-28
  scope: {type: general}
  description: >
    [GENERAL] Works on: EURUSD, GBPUSD, XAUUSD.
    Break of the 00:00-07:00 London range during the first London hours.
    Stop at the middle of the range, fixed R target, flat by 16:00.
  tags: [breakout, session, forex, gold]
  lineage: {parent: null, origin: human, changes: []}

market:
  symbols: [EURUSD, GBPUSD, XAUUSD]
  timeframes: [M5, M15]
  context_timeframes: [H1, D1]

session:
  timezone: Europe/London
  entry_windows: [["07:00", "10:00"]]
  flatten: {at: "16:00", before_weekend: true}

params:
  rr: 1.5
  buffer_atr: 0.1
  min_range_atr: 0.25
  max_range_atr: 1.2
  adx_min: 20

indicators:
  atr:    {fn: atr, length: 14}
  atr_d:  {fn: atr, length: 14, tf: D1}
  ema_h1: {fn: ema, length: 200, tf: H1}
  adx:    {fn: adx, length: 14}
  asia:   {fn: session_range, start: "00:00", end: "07:00"}

filters:
  - {name: range_done,   when: asia.complete}
  - {name: range_min,    when: asia.size > $min_range_atr * atr_d}
  - {name: range_max,    when: asia.size < $max_range_atr * atr_d}
  - {name: spread_ok,    when: spread < 0.1 * asia.size}

open:
  long:  {trigger: "cross_above(close, asia.high + $buffer_atr * atr)", order: {type: market}}
  short: {trigger: "cross_below(close, asia.low - $buffer_atr * atr)",  order: {type: market}}
  max_per_day: 1
  one_position: true

close:
  stop_loss:   {price: asia.mid, min_atr: 0.5, max_atr: 4.0}
  take_profit: {r: $rr}
  break_even:  {at_r: 1.0, lock_r: 0.05}

risk:
  size: default
  daily_loss_limit_r: -3

evolution:
  tune:
    rr:            {min: 1.0, max: 3.0, step: 0.25}
    buffer_atr:    {min: 0.0, max: 0.3, step: 0.05}
    max_range_atr: {min: 0.6, max: 2.0, step: 0.1}
  optional_filters:
    - {name: trend_h1_l, when: "close > ema_h1", side: long}
    - {name: trend_h1_s, when: "close < ema_h1", side: short}
    - {name: adx_min,    when: "adx.adx > $adx_min"}
  max_changes_per_version: 2
  objective: expectancy_r

learn:
  context:
    range_atr: asia.size / atr_d
    dist_ema_h1_atr: (close - ema_h1) / atr
```
