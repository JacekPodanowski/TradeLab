# What TradeLab expects from you: the result file

TradeLab tests every idea on 10 years of its own M1 prices, after costs. Your job is to bring **many ideas,
broadly**, each **exact enough to code**, with its source. Any source is welcome: Reddit, forums, blogs, papers,
repos, strategy libraries.

**The draft check.** A FORMATION or STRATEGY item may carry a draft file in a fenced `yaml` block whose
first line names the target file (`# formations/<id>.yaml` or `# strategies/<family>/v1.tsf.yaml`).
Python runs TradeLab's validator on it, and TradeLab's Manager reviews it against your Rules before it is
tested: a valid draft that matches the Rules saves it the most work. Use only what
`vocabulary.md` lists. If the idea needs something that isn't there, give the rules in words and say what is
missing; that is fine.

## Before you search

- `failed.md`: every idea we already tested and rejected, with its numbers. Don't bring them back unless
  you have new evidence, and then name the failed line you revisit.
- `known.md`: what we test now and what we have seen.
- `costs.md`: what a trade costs us per symbol. An edge smaller than about 4 × the round trip rarely
  survives.

## The file: `results/<topic id>.md`, at most 150 lines, at most 5 items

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

```yaml
# formations/<id>.yaml
(a draft in the shape of formation_example.yaml, only for a FORMATION)
```

## Good places for future searches
- URL: one line why (say if it was blocked)
````

- **Kinds:** STRATEGY (complete trading rules), FORMATION (a pattern plus a claim of what price does next,
  within a time), RULE (a filter or fact usable in a strategy), LEAD (worth a deeper look, not testable yet),
  NOT-TO-TRADE (evidence that something loses).
- **FORMATION or STRATEGY?** If it has entry, stop and exit, it's a STRATEGY. If it says "after X, price
  tends to move Y within Z", it's a FORMATION. The claim is traded with a 1-ATR stop and a `move_atr` target,
  over a horizon of at most ~50 bars.
- **Our markets:** XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD. Bars from M1 to H4 trade; D1 is
  context. Slow strategies (H1 to weekly) are as welcome as intraday ones.
- **Draft ids:** lowercase letters, digits and `_`. The id equals the file name (formation) or the folder
  name (strategy).
- Never invent a URL or a number. Write "unknown" where you don't know.
