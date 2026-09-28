# TSF: Trading Strategy Format, v1.0

TSF is a single YAML file (`*.tsf.yaml`) that fully describes one version of an intraday strategy.
It is designed to be:

- **Portable.** No account numbers, lot sizes or broker symbol names. It runs on any MT5 account.
- **Readable.** Keywords like `open`, `close`, `trigger`, `filters`, `stop_loss` read almost like English.
- **Evolvable.** The author declares which parameters the bot may tune and in which ranges. The bot never edits a file; it writes a new version.
- **Powerful when needed.** An optional `python:` block adds custom indicators, conditions or a full `on_bar` hook. Files are shared between trusted people and reviewed before use.
- **Can't break the trader.** Strategies only emit Signals. Orders, stops and position management always stay in the tested foundation layers.

---

## 1. File skeleton

```yaml
tsf: "1.0"            # format version (required)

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
| **Bar time = close time** | A bar's time is its **close** time in `session.timezone`. The M5 bar covering 09:30–09:35 has time `09:35`. (MT5 uses open time; the engine converts.) |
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
    origin: human              # human | lab | fork | specialize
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

- `meta.scope` is required. The first line of `description` must match it: `[GENERAL] Works on: …` or `[ADJUSTED: <group or symbol> (<symbols>)] Based on <base>.` That way anyone reading the file, including the bot, the AI agent or a friend you share it with, sees immediately what it is for.
- An adjusted file may only trade symbols listed in `scope.adjusted_for.symbols`, and its id must be `<base family>_<tag>`.
- The `tag` is either a group from `config/symbol_groups.yaml` (`au` = gold, `ag` = silver, `fx` = forex majors, `jpy` = yen pairs, `usidx` = US indices, `euidx` = EU indices, `crypto`) or a single lowercase symbol (`nas100`, `eurusd`).
- An adjusted file is a complete standalone file. It doesn't "inherit" at runtime, so it can be shared on its own. `base` is only there to record where it came from.

**`overrides` vs adjusted.** Use `overrides:` (§3.13) for *practical* per-symbol differences that belong to the general idea: trading hours, time zone, crypto weekends. Use an **adjusted strategy** when a symbol deserves its **own tuning and its own track record**.

**Favourites.** A general strategy keeps track of which symbols suit it:

- The analyzer maintains a live **fit** table for every variant: per **symbol × timeframe** track (e.g. `EURUSD@M15`), plus per symbol and per timeframe totals, with N, E, CI and a verdict. `FAV` = CI entirely above 0, `AVOID` = CI entirely below 0, `OPEN` = not enough evidence yet. It is shown in `results/families/<family>.md` and the web panel, and saved in `results/data/fit.csv`.
- When the evolver writes a new version of a general strategy, it records a snapshot in `market.favorites` / `market.avoid`. It may also drop an `AVOID` track, timeframe or symbol (see EVOLUTION.md).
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

If `before_weekend: true` is set without `at`, positions are closed 15 minutes before the symbol's last session of the week ends.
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
| `bbands` | `length=20`, `mult=2.0` | `upper`, `mid`, `lower`, `width` |
| `keltner` | `length=20`, `mult=1.5` | `upper`, `mid`, `lower` |
| `donchian` | `length=20` | `upper`, `lower`, `mid` |
| `supertrend` | `length=10`, `mult=3.0` | `line`, `dir` (+1/−1) |
| `squeeze` | `bb_length=20`, `bb_mult=2.0`, `kc_length=20`, `kc_mult=1.5` | `on` (bool), `fired` (bool, first bar after a squeeze ends), `bars_on` |
| `vwap` | `anchor="00:00"` (session time), `bands=[1,2]` | `value`, `upper1`, `lower1`, `upper2`, `lower2` |
| `session_range` | `start`, `end` **or** `minutes` | `high`, `low`, `mid`, `size`, `open`, `close`, `complete` (bool), `just_completed` (bool, true only on the bar that completes it) |
| `prev_day` | `rollover="00:00"` | `open`, `high`, `low`, `close`, `mid`, `range` |
| `price_at` | `time`, `day_offset=0` (in trading days, so −1 on Monday = Friday), `field=close` | value (NaN until that time has passed) |
| `stdev`, `zscore`, `roc` | `source=close`, `length` | value |
| `highest`, `lowest` | `source`, `length` | value (also available as functions) |

Time-based indicators (`session_range`, `vwap`, `prev_day`, `price_at`) read their times in `session.timezone`. Add `timezone:` to use a different one, e.g. `{fn: prev_day, rollover: "17:00", timezone: America/New_York}` for the FX daily candle.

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

**Values:** `open high low close volume spread`, indicator names and outputs, `$params`, numbers, `true`/`false`.
**Operators:** `+ - * /`, `< <= > >= == !=`, `and or not`, parentheses, and `x[n]` lookback.

**Functions**

| Function | Meaning |
|---|---|
| `cross_above(a, b)` / `cross_below(a, b)` | `a` crossed `b` on the last closed bar |
| `highest(x, n)` / `lowest(x, n)` | Max/min of the last `n` bars |
| `rising(x, n)` / `falling(x, n)` | `x` strictly rising/falling for `n` bars |
| `bars_since(cond)` | Bars since `cond` was last true |
| `between(x, lo, hi)` | `lo <= x <= hi` |
| `abs min max round` | Math |
| `time_in("HH:MM","HH:MM")` | Bar close time inside the window |
| `time_is("HH:MM")` | Bar close time equals this (e.g. the 15:30 bar) |
| `weekday_in(mon, fri)` | Day filter |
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
  short:
    trigger: cross_below(close, asia.low - $buffer_atr * atr)
    order: {type: market}
  max_per_day: 1                 # entries per track (symbol × timeframe) per day, both sides combined
  one_position: true             # no new entry while this variant holds this symbol
  allow_reverse: false           # true: an opposite trigger closes and reverses
```

Omit `long` or `short` for a one-sided strategy.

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
```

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
  daily_loss_limit_r: -3         # this variant stops for the day after -3R
  cooldown_bars_after_loss: 0
```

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
      ...                           # df: pandas DataFrame of closed bars (open, high, low, close, volume, spread)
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
- Code **emits Signals only**. It never talks to the broker. Sizing, orders, stop-loss, take-profit, trailing and flatten are always handled by the trader layer, and a stop-loss is still required on every signal. A bug in strategy code can therefore cause a bad signal, but it can't break position management.
- Any library installed in the bot image can be imported. A call that takes longer than 1 s is logged as a warning (`W-SLOWPY`), and an exception skips that bar for that variant and is logged (`E-PY`). The bot keeps running.
- The evolver **never** writes or changes Python code. Code changes come from people or the AI agent, as a new version, through a reviewed commit or PR.

---

## 4. Versions and immutability

- File path: `strategies/<meta.id>/v<meta.version>.tsf.yaml`. Identity: `<id>@v<version>`, e.g. `london_breakout@v3`.
- When a version is first loaded, its sha256 is saved in `variants`. **If an existing version file is changed afterwards, the bot refuses to run it** and tells you to save it as a new version (`tradelab fork`). This protects the link between results and the exact rules that produced them.
- `v1` (the original) is never written by the bot. v2+ from the lab carry `meta.lineage.changes`, which explain *what*, *why* and *with which evidence*. See [EVOLUTION.md](EVOLUTION.md).

## 5. Sharing a strategy

1. Send the one `.tsf.yaml` file. Any version works; it's self-contained, including any code.
2. The receiver drops it into `strategies/_inbox/`. **The bot never loads anything from `_inbox/`.**
3. `tradelab validate strategies/_inbox/x.tsf.yaml` checks the schema, compiles the expressions, checks the symbol map, and runs a short backtest. It also prints the `python:` block for review.
4. **Review = approval.** `tradelab import strategies/_inbox/x.tsf.yaml` moves it to `strategies/<id>/` (as the next free version with `origin: fork` if the family already exists). Commit it, ideally as a PR so the AI agent can pre-review the code and you can merge it. Once it's committed to `main`, the bot picks it up.

## 6. Validation errors (examples)

| Code | Meaning |
|---|---|
| `E_SCHEMA` | Missing or unknown key, or a wrong type |
| `E_EXPR` | Expression doesn't compile, or uses an unknown name or function |
| `E_NO_SL` | `close.stop_loss` is missing |
| `E_TUNE_NOT_PARAM` | `evolution.tune` names something that isn't in `params` |
| `E_HOLD_FOREVER` | No `flatten`, no `max_hold` and no `before_weekend` |
| `E_TF_TIME` | A time used by `time_is()`, `price_at` or `session_range` never falls on a bar close of one of the `timeframes` (e.g. `time_is("15:30")` on H1) |
| `E_TF_ORDER` | A timeframe in `context_timeframes` used with `tf:` is smaller than a trading timeframe |
| `E_SYMBOL_MAP` | A symbol isn't mapped for the current broker |
| `E_HASH_CHANGED` | An already-used version file was edited |
| `E_SCOPE` | `meta.scope` is missing, or the `[GENERAL]`/`[ADJUSTED: …]` description line doesn't match it |
| `E_SCOPE_SYMBOLS` | An adjusted strategy lists a symbol that isn't in `scope.adjusted_for.symbols`, or its id isn't `<base>_<tag>` |
| `E_PY_SYNTAX` | The `python:` block doesn't compile, or `@indicator`/`@condition` signatures are wrong |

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
