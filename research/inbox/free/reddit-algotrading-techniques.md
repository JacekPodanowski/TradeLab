# reddit-algotrading-techniques

Searched: Reddit via Atom feeds (r/algotrading), then followed the off-site links. Result: **1 strategy, 1
negative result, 3 process rules.** Blocked: **all Reddit HTML pages and all `.json` endpoints (403 hard
block); old.reddit.com (empty shell); r.jina.ai (403).** Only **4 Reddit requests succeeded** before
rate-limiting escalated into a hard block — this is a thin sweep, not a systematic one.

**Quality filter:** r/algotrading is currently ad-heavy (site link in the body, "validated against live
trading", no code). Half the posts were astroturf and are discarded below. Nothing here is replicated.

---

## 1 · STRATEGY · NQ 20-candle breakout, three candle sizes — same edge, priced very differently

**Rules:** NQ futures. Long-only breakout of the **prior 20 candles' high**. Stop **1 ATR**, target **2 ATR**.
Full session, one contract, 100k account. April 2021 – March 2026. Same code all three runs — the *only*
variable was candle size. Costs charged both sides: **$2.50/contract + half a tick slippage per side**.

| Candle | Trades | Win rate | PF | Gross | Costs | **Net** | Max DD |
|---|---|---|---|---|---|---|---|
| M5 | 11,736 | 34.1% | 0.98 | +72.9% | $117,360 | **−44.5%** | 67% |
| M15 | 4,126 | 37.1% | 1.07 | +141.4% | $41,260 | **+100.1%** | 21.4% |
| H1 | 1,212 | 42.3% | 1.10 | +87.6% | $12,120 | **+75.5%** | 17.7% |

**Source:** u/person-person12, r/algotrading, https://www.reddit.com/r/algotrading/comments/1wxrg86/same_nq_breakout_rules_three_candle_sizes_100_on/
(posts a vendor link — promotional, but the numbers are internally consistent and the author volunteers the confounders)

**Evidence:** 17,074 trades over three runs. The finding is not the strategy but the **cost curve**: win rate
slid only 42.3% → 34.1% and PF 1.10 → 0.98 as candles shrank, while the execution bill went $12k → $117k. M5
was *gross profitable* and still lost two thirds of the account. Author: "PF 0.98 on the fast one and 1.10 on
the slow one is the same strategy, priced twice." M5 needed ~1.09 gross just to cover execution.

**Critique:** Holding 1 ATR / 2 ATR *fixed* keeps the rule constant but **not trade size** — the M5 trade is
much smaller yet pays the same $5 round turn, so this conflates edge-per-trade with cost-per-trade. A wider
M5 target would spread the bill over fewer, bigger trades. Also: one instrument, one direction, five years,
mostly-uptrending window, no OOS split, single unreplicated author.

**Survives costs?** **At M15/H1 on his numbers, yes** — and those are *futures* costs. Our NAS100 **CFD** adds
spread + commission + overnight swap, and H1 holds through rollover, so swap is missing from that table. **M5
fails, and fails on costs rather than on the setup.**

**Next step:** Test on NAS100 CFD with **our** cost model. Two variants, because the confound matters:
(a) published fixed 1 ATR / 2 ATR; (b) **cost-proportional** target/sizing so each trade pays a constant
*fraction*, not constant currency. If (b) rescues M5, that loss was a sizing artifact, not a timeframe verdict.
Also locate the crossover candle size where PF crosses ~1.09 on our spreads.

---

## 2 · NOT-TO-TRADE · The Nasdaq "20/80 level" claim is falsified by its own placebo test

**Rules as claimed:** NQ, NY morning, fade the level when price ends in **20 or 80**, 10-pt stop, 15-pt target.
Claimed win rate **65%**.

**Source:** u/RonnieBarko, r/algotrading, https://www.reddit.com/r/algotrading/comments/1wxitxw/i_tested_a_65_winrate_nasdaq_2080_strategy_then/

**Evidence:** Author tried to reproduce it and **could not**. M5: 247 signals, 46.4% WR (vs 65% claimed). Too
many ambiguous M5 bars, so reran M2: 119 signals, **41.0%**. Counting *every* ambiguous trade a winner: 50.4%.
Then the decisive step — ranked 20/80 against **all 45 decimal-ending pairs**: **23rd of 45** at M5, **30th of
45** at M2. Later M1 spot check: 42.9%, again 30th of 45. **29 arbitrary ending-pairs beat 20/80.**

**Critique:** Small samples (119–247), one instrument, one session, no OOS. The author is explicit that this
does *not* disprove the original trader's discretionary strategy — only the measurable 20/80 claim.

**Survives costs?** Moot: **the gross effect isn't there.** 41% on a 10/15-pt bracket loses before costs.

**Next step:** **Do not build.** This is new *evidence against* our `known.md` lead "Round-number reaction for
NAS100 and BTCUSD" — from someone trying to make it work. Recommend marking it tested-and-dropped. **The
reusable part is the method:** build the placebo version of every level claim (here: all 45 decimal endings)
and require the claimed level to rank top-few. A "special level" ranking 30th of 45 was never special.

---

## 3 · RULE · Placebo-test every backtest against a plain control, not just buy-and-hold

**Rules (process):** For each candidate, run ~200 **placebo** variants — random entry timing, same market,
period, trade count, hold lengths and costs — and score the real strategy against its own placebos. Then run a
**plain control**: an untuned rule needing no signal (price above its 50/100-day MA, else cash). Beating random
timing but losing to a boring MA has found nothing.

**Source:** u/Embarrassed-Ad-7032 (author of tickfloor, bias disclosed), r/algotrading, https://www.reddit.com/r/algotrading/comments/1wxsqy6/i_ran_a_randomtiming_placebo_on_484_backtests_85/

**Evidence:** 484 strategies; 85 beat buy-and-hold after costs vs **~29 expected by chance** (90% interval
17–48) — the placebo test *passes*. But of the pure-timing subset (261 rules), 19 beat it vs 5.6 expected, and
**17 of those 19 were crypto**; the 113 non-crypto timing rules (61 ETF, 52 US stock) produced **2**. Plain MA
control: of those 17 crypto winners only **6** also beat the best of three untuned MA rules after costs, and
only **2** by more than 5 pts/year. Mean excess for the 17 was **11.6 pts/yr vs 17.8 for the best plain rule**
— the boring rule won. Author's point: the placebo bar is **weaker** than a plain control, and most excess was
explained by "avoiding drawdowns".

**Critique:** Self-reported, crypto-heavy, one crypto cycle; strategies share coins and crashes so the
effective sample is far below the counts. Author notes **none survive multiple-testing correction**, and his
controls were fixed *after* seeing the placebo result.

**Survives costs?** N/A — but he compared after costs throughout, which is the part to copy.

**Next step:** Make this our gate for any new lead: (1) random-timing placebo, (2) untuned plain-MA control,
(3) state whether it survives multiple-testing correction. Extends our existing note "Cost over 20-25% of the
target: a warning" — costs are necessary but not sufficient; a lead must also beat boring.

---

## 4 · RULE · Score equity curves on a fixed-base index, not on running balance

**Rules (process):** Report as an index: 100 at start, then 100 + cumulative profit ÷ **starting** account size.
Treat position weights as config and **recompute the entire history** when weights change instead of applying
new weights forward only.

**Source:** u/david19790, r/algotrading, https://www.reddit.com/r/algotrading/comments/1wxs0kg/started_tracking_my_multi_system_account_as_an/

**Evidence:** None formal — a reporting practice. Same monthly returns, two conventions: % of current balance
compounds so late months look huge and you size up because the curve *feels* steep. "The gap at the end is
compounding, not skill." Changing weights mid-history otherwise leaves the curve half one portfolio and half
another.

**Critique:** Anecdotal, no numbers. A convention, not an edge.

**Survives costs?** N/A.

**Next step:** Cheap — emit the fixed-base index alongside any running-balance curve, and recompute history on
weight changes. Item 1 is entirely a cost comparison, so we need a curve convention that compounding can't
flatter.

---

## Discarded (recorded so nobody re-reads them)

- **Polymarket engine, "validated against live trading"** — prediction market, not our markets; one sentence
  plus a screenshot. Astroturf.
- **AI agent: where to draw the line between alert and execution** — trust discussion, no rules, no data.
- **Inverse control pattern** (build the opposite-side trade on the same decision-time snapshot; use the
  opposite price *actually available*, else record no decision) — reached by following a r/algotrading link to
  https://forecastlab.online/patterns/inverse-controls. **Discarded as a source**: design-agency content
  marketing, no data, no author, weather-model case study. Sound idea, same as item 3's plain control but
  per-decision; park it.
- **XAUUSD tick backtest, MA12/34 cross + RSI(14) filter, 1H** — https://github.com/AluminumShark/Tick-Backtest
  (found via search while following the tickfloor link, not Reddit). PF 2.62 → 1.80 train/validation, but only
  72/66 trades, 48.6% WR, and **GA-optimized parameters** (64 pop, 128 gen, Sharpe fitness) — parameter search
  on ~70 trades overfits, and it's near our dropped `ema_pullback` / `donchian_trend`. Not worth a test.

---

## Good places for future searches

- **Reddit `.rss` is the only working Reddit surface.** Append to any subreddit, thread or search URL:
  `https://www.reddit.com/r/<sub>/top/.rss?limit=25&t=month` (also `/new/`, `/hot/`) ·
  `https://www.reddit.com/r/<sub>/comments/<id>/.rss?limit=50` (**thread + all comments in one request**) ·
  `https://www.reddit.com/search.rss?q=<query>&restrict_sr=on`.
  Headers: UA + `Accept: application/atom+xml,...` + `Accept-Language` **only**. **Do NOT send
  `Accept-Encoding` or use `--compressed` — that alone triggers the hard 403.**
- **~1 request per 30–60s per IP, shared by all agents. Never parallelise, never retry a 429 or 403.** A 429
  escalates into a hard block; recovery is ~3.5 min of doing nothing. Full rules in `researcher.md`/`locked.md`.
- **Not yet read this run:** https://www.reddit.com/r/quant/ , https://www.reddit.com/r/Forex/ ,
  https://www.reddit.com/r/trading/ — same `.rss` trick. r/quant was the intended next stop when the block hit.
- https://www.agenticks.ca/ — linked from item 1; vendor, claims unverified.

## Data-access note for the Manager

This run cost ~4 successful Reddit requests; the bottleneck is Reddit's per-IP budget, not method. If Reddit is
to be a regular source: (a) an authenticated account's `user=`/`feed=` RSS params (Reddit has said RSS is the
next surface to close, so it may not last), (b) official OAuth API (self-signup closed Nov 2025, needs
approval), or (c) accept ~1 req/min and budget research time to match.