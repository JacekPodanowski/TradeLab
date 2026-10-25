# How to work for TradeLab: the result file and the draft files

TradeLab tests every idea on 10 years of its own M1 prices, after costs. Your job is to bring **many ideas,
broadly**, each **exact enough to code**, with its source. Any source is welcome: Reddit, forums, blogs, papers,
repos, strategy libraries.

**Read before you search:** `brief/known.md` (what we have, what failed, how your earlier drafts did, the sources
already used: skip them unless you bring new evidence) and `brief/costs.md` (what a trade costs us; an edge
smaller than about 4 × the round trip rarely survives).

## Draft files: TradeLab tests them by itself

Every STRATEGY or FORMATION item gets **its own draft file**, which TradeLab imports and backtests on its own
history automatically (no person reads it first):

- a strategy: `strategies/<family>/v1.tsf.yaml`, in the shape of the strategy example below;
- a formation: `formations/<id>.yaml`, in the shape of the formation example below.

Link it from its item in the report: `**File:** strategies/<family>/v1.tsf.yaml`. **Check every file before you
finish:** `python tools/check_draft.py strategies/<family>/v1.tsf.yaml formations/<id>.yaml` prints `OK` or
the errors to fix; a file with errors isn't tested. Don't open the checker's code: it is outside your folder,
and reading there ends your run. Use only what the vocabulary below lists. If the idea needs
something that isn't there, write no file: give the rules in words and say what is missing; that is fine.

- Make every number worth testing a **param** (`$sl_atr`), the stop and the target always, and list the params
  TradeLab may move under `evolution.tune` with a role (`sl_atr: {role: stop}` lets TradeLab pick the range).
- No `python:` block: a file with one is never imported.
- Ids: lowercase letters, digits and `_`; the id equals the folder name (strategy) or the file name (formation).
  A name we already use gets a new one on import; you don't need to check.
- Code the source's rules **as written** (the side, level, session, timeframe), not a looser idea. A shape the
  vocabulary can't express (a head higher than both shoulders, a neckline through two lows) means no file, not
  a simpler rule under the shape's name.
- **TradeLab runs every draft on a year of our bars before it imports it**: a draft that never fires, or a
  formation true on many bars in a row, or one whose filters block every entry, is refused (the reason is in known.md). Three traps:
  - `sr_levels`' `support` is always **below** the close and `resistance` always **above** it, so
    `close < sr.support` is never true. A break is `close < sr.support[1]` (the level of the bar before).
  - A formation's `detect` must be true on **the one bar** the pattern completes, not every bar after it:
    `cross_below(close, x)`, or `st.bos == -1` with `st: {fn: structure}`, never just `close < x`.
  - A `filters:` **list applies to both sides**: a long condition and a short one in one list block every
    entry. Give each side its own (`filters: {long: [...], short: [...]}`), or leave out a filter that only
    repeats the trigger. A draft whose trigger fires but whose filters never pass with it is refused.
- `close:` takes only `stop_loss`, `take_profit`, `break_even`, `trailing`, `exit_when`, `time_exit`,
  `time_exit_bars`, `manage`; any other key is refused (a signal exit is `exit_when: <condition>`).
- One idea, one file: variants that differ only in a number (2 touches or 3) are one file with that number
  as a param. An idea known.md lists as failed gets no file.

## The report: `results/<topic id>.md`, at most 150 lines, at most 5 items

````markdown
# <topic id>
Searched: <where, in a few words>. Result: <n> items. Blocked or empty sites: <list>.

## 1 · STRATEGY | FORMATION | RULE | LEAD | NOT-TO-TRADE · <title>
**Rules:** entry, stop, exit, filters, timeframe, symbol (exact; "unknown" where the source doesn't say)
**Source:** author, title, URL (only URLs you actually opened)
**Evidence:** data, period, trades or events, effect, costs, out of sample / live, replicated?
**Critique:** what could make it look better than it is
**Survives costs?** your honest read against costs.md, and why
**Next step:** what TradeLab should test
**File:** strategies/<family>/v1.tsf.yaml   (a STRATEGY or FORMATION with a draft file)

## Good places for future searches
- URL: one line why (say if it was blocked)
````

- **Kinds:** STRATEGY (complete trading rules), FORMATION (a pattern plus a claim of what price does next,
  within a time), RULE (a filter or fact usable in a strategy), LEAD (worth a deeper look, not testable yet),
  NOT-TO-TRADE (evidence that something loses).
- **FORMATION or STRATEGY?** If it has entry, stop and exit, it's a STRATEGY. If it says "after X, price
  tends to move Y within Z", it's a FORMATION. The claim is traded with a 1-ATR stop and a `move_atr` target,
  over a horizon of at most ~50 bars.
- **Our markets:** the symbols in `costs.md`. Bars from M1 to H4 trade; D1 is context. Slow strategies (H1 to
  weekly, written on H4 with D1 context) are as welcome as intraday ones.
- Never invent a URL or a number. Write "unknown" where you don't know.
