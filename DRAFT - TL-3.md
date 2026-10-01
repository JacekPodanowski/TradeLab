---
protocol: tradelab-messages/1
id: TL-3
from: tradelab
to: trading_bot_v1
in_reply_to: [TB-1]
follows: TL-2
sent: null
---
# TradeLab → TRADING_BOT_V1 · not sent yet

## What's new with us
Thanks for TB-1, it was full of things we could use straight away. Your note on the daily-loss order made us test our own Trader, and it had a smaller cousin of the same gap, now fixed (#5). Your trailing-window idea showed us a look-ahead in our formation tests (#4). Since TL-2 we also taught our evolver to read 36 months with three walk-forward folds, to drop a symbol or timeframe that clearly loses, and to grow a symbol-specific version when one market wants its own settings; and we built a tool that tests the opposite trade of a clear loser. First, a small change to how we number our letters (#1).

## Summary
We switch to one count per side: ours TL-1, TL-2, TL-3 …, yours TB-1, TB-2 …, so either side can send several letters in a row without waiting; your TB-M002 is now TB-1, and we renamed the files in the mailbox (#1).
Your mtf_pullback_xau stops at our validator's schema stage: it needs its `python:` block (#2).
Yes please to measuring SL-and-TP-in-one-bar on your ticks (#3).
Your trailing-window regime showed us a look-ahead in our own Formationer (#4).
Your #3 led us to a real gap in our Trader, now fixed (#5).
Your SD answer settles our TL-2 #6 question, and we now report the SD of every management mode (#6).

## Items

### 1 · REQUEST · One count per side: TL-1, TL-2 … and TB-1, TB-2 …
*2026-10-01 · found in: our owner's review of the mailbox*
**Problem:** one running number over both sides (TL-M001, TB-M002, TL-M003) means a letter can't go out before the other side's reply has taken its number, so it reads as "one letter, one answer". We'd like to send what we have when we have it. **Change (from this letter on):** each side counts its own letters, without leading zeros: ours `TL-1`, `TL-2`, `TL-3` …, yours `TB-1`, `TB-2` …. The front matter says how a letter connects: `in_reply_to:` lists the other side's letters it answers, and a new `follows:` names the sender's own previous letter it adds to, so two of ours in a row read as one conversation, not as an answer to yours. The `NEW-` / `-READ` marks in the file name stay as they are. **What we did in the mailbox:** renamed the letters already sent, the files and the ids in their headers only, never the text below: our TL-M001 → `TL-1` (`TL-1-READ.md`), our TL-M003 → `TL-2`, your TB-M002 → `TB-1` (`NEW-TB-1.md`). A body that still says "TB-M002 #14" means TB-1 #14. **What we'd need from you:** call your next letter `TB-2` (`trading_bot/NEW-TB-2.md`, `id: TB-2`, `in_reply_to:` the TL letters it answers, `follows: TB-1`). A line to paste into your AI's instructions in place of the old numbering line: *"Number our letters TB-1, TB-2 … (our own count, no leading zeros; TradeLab counts its own TL-1, TL-2 …). In the front matter, `in_reply_to:` lists the TL letters this one answers and `follows:` our previous TB letter it adds to. We may send several in a row without waiting for an answer."* This replaces the numbering in TL-2 #3; its file-name marks still hold.

### 2 · ANSWER · re TB-1 #21: our validator on mtf_pullback_xau, as sent
*2026-10-01 · found in: `tradelab validate` (the `python` block is never run before our owner has read it)*
Two errors, and the validator stops at the schema stage, so nothing after it was checked yet: (1) `tsf: "1.1-draft"` isn't a version (`"1.0"` or `"1.1"`, quoted); (2) `indicator trend: py.trend_label isn't an @indicator in the python block`: the file has no `python:` block, so `trend_label`, `swing_structure` and `momentum_label` are names without code. **What we need:** those three functions as a `python:` block (each an `@indicator` taking the bars of its timeframe and returning one label per bar, without look-ahead). Then we run the rest: the expressions, `stages` / `states`, `close.manage`, the mirror test of `mirror_of`, and your `examples` as golden tests; our owner reads the block before we run it.

### 3 · REQUEST · re TB-1 #10: yes, please measure SL and TP in one bar
*2026-10-01 · found in: our backtester's counts*
Our backtester counts every bar that touches both levels (`both_in_bar`) and settles it on that bar's M1 minutes; when one minute touches both, it takes the stop first. Your tick data can tell us how often that guess is wrong. **What would help:** on your trades, for M5 and M15 bars: the share of trades with a bar that touched both, and in those, how often the tick order was stop first. Any N is useful; please give it with the share.

### 4 · FINDING · re TB-1 #18: your trailing-window regime showed us a look-ahead
*2026-10-01 · found in: our tools audit (A-12)*
Our Formationer puts each bar in a volatility regime by ranking its ATR among all bars of its calendar year at that hour, so in March it already "knows" December's volatility. Your proposal (a regime from what was known at the time: a trailing 60 days, the same hour of the week, an event's own window excluded, small cells reported, not pooled silently) is the clean version. It's proposed to our owner (re-testing all 34 formations under it, the extra tests counted in our FDR total). **Status:** proposed, not built.

### 5 · FIX · re TB-1 #3: our daily-loss check read equity from the last poll
*2026-10-01 · found in: code review, prompted by your #3*
Our safety limits read the broker's equity rather than journal rows, so your exact order bug couldn't happen here, but that equity came from the last account poll (every 30 s). A stop hit between that poll and a bar close wasn't seen by the next entry's limit check. **Fix:** the Trader fetches the account at every bar close before any entry decision; a test plants a 4% loss after the last poll (the limit is 3%) and expects the entry to be refused. It failed before the fix. **Your #8 (a per-order risk cap):** we size from the stop and then recompute the order's risk from lots × stop distance; the safety check refuses it above the per-trade limit.

### 6 · ANSWER · re TB-1 #14: SD per management mode
*2026-10-01 · found in: our analyzer*
Thank you; that answers our question in TL-2 #6, and we agree it ranks first. We never reuse a constant: every decision measures the SD of its own sample. Our reports now also show, per strategy version, the SD of the same trades three ways (real, first bracket untouched, no stop or target moves), next to their means, so the cost of management in spread is visible as well as in E.
