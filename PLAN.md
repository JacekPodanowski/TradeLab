# PLAN.md: the Inventor's plan

The Inventor's file (INVENTOR.md, owner 2026-10-06): where the app is going, what is being invented, researched
and built, and what waits for the Lab. The Executor writes only its Last runs line, its log lines and `Sent:` count in the Day plan, Waiting for
the Lab, the Research plan and For the Inventor; the Keeper (KEEPER.md) its Last runs line, Research plan → Sent, the arrived
lines of Waiting for the Lab and For the Executor; the Developer (DEVELOPER.md) its Last runs line and its taken or
finished items in For the Developer. **At most 200 lines, the Day plan not counted** (owner, 2026-10-07; 2026-10-18): a dead or finished item leaves as
one line in Done; a handoff is at most 3 lines.

**Goal:** strategies that make the most profit after costs, proven on our data (knowledge/README.md: Proven).
**Phase 4 target (owner, 2026-10-09): 10 proven profitable strategies, then live with real money
(the owner decides). Score: 7 of 10 (2026-10-19: xauusd_h4_donchian v8 joins, one bet with breakout_ema; 2026-10-18: xauusd_h4_breakout_ema v3 joins, the first drift rule to beat its timing placebo; 2026-10-15: tokyo_fix_gotobi v1 joins, on the demo; 2026-10-13: keltner_breakout v3 joins; 2026-10-12: ger40_h1_dual_ma_long_trend; the two gold breakouts are drift candidates, I-023)** (Proven = knowledge/README.md; the holdout
exam comes before real money):
- **index_orb@v2** (NAS100 opening-range breakout; replaced v1 2026-10-09): 10Y +0.16R ±0.09 on 1,676; placebo p
  0.001; cost-fragile: break-even ~2-3 points of slippage a fill (audit A-25); NAS100 only (6 other opens failed).
- **supertrend_ema200_trend@v4** (H1/H4 Supertrend flip, EMA 200, the H4 trend; BTCUSD, XAUUSD; a 3-ATR stop, replaced
  v2 2026-10-09): 3Y +0.21 ±0.14 on 471, 5Y +0.14 ±0.11, 10Y +0.17 ±0.09 on 1,312; placebo p 0.015/0.001; 3x slippage
  10Y +0.135. Trades on the demo.
- **ger40_h1_dual_ma_long_trend@v1** (harvested; long GER40 at the 17:00 Berlin H1 close above SMA 185 and SMA 16, 67/185-
  point bracket, held up to a day; proven 2026-10-12): 3Y +0.26 ±0.13 on 283, 5Y +0.15 ±0.10, 10Y +0.11 ±0.07 on 950;
  direction placebo p 0.001, **timing placebo p 0.012 / 0.002** (buying at 17:00 any day: +0.01R), 3x slippage 10Y +0.074.
- **keltner_breakout@v3** (harvested; long on a close above the upper Keltner band, out below its mid-line, a 1.5-ATR stop;
  BTCUSD, XAUUSD, NAS100, XTIUSD, GER40 H1/H4; proven 2026-10-13): 3Y +0.11 ±0.07 on 1,748, 5Y +0.07 ±0.05, 10Y +0.05 ±0.04
  on 5,209; direction and **timing placebo p 0.001 / 0.001**. v6 on the demo. **v9 (+ the 12-month gate, 2026-10-17) the strongest:**
  3Y +0.21 ±0.09 on 981, 5Y +0.15 ±0.08, 10Y +0.12 ±0.06 on 2,205; score 3.13 / 2.68 / 2.98 vs v6 2.43 / 2.11 / 2.20; placebo and timing
  p 0.001; 3x slippage 10Y +0.075 ±0.058 (passes). The Lab's switch decides v6 → v9.
- **tokyo_fix_gotobi@v1** (harvested; short USDJPY/EURJPY/GBPJPY at the 09:55 JST fix on gotobi days, 25 min hold, 20-pip stop; proven 2026-10-15): 3Y +0.26 ±0.09 on 162, 5Y +0.17 ±0.04 on 813, 10Y +0.08 ±0.02 on 1,629; direction placebo p 0.001 (flipped -0.29R); **thin:** 3x slippage 10Y +0.026 ±0.023; GBPJPY loses on 10Y. On the demo (worked.md K-fx-001).
- **xauusd_h4_breakout_ema@v3** (harvested MQL5 rule: long gold on an H4 close above the 20-bar high, above the EMA 200, 2R;
  v3: only in a year up > 10%; proven 2026-10-18): 3Y +0.46 ±0.23 on 106, 5Y +0.42 ±0.22 on 111, 10Y +0.27 ±0.17 on 178;
  direction placebo p 0.001, **timing placebo p 0.005 / 0.038** (v1's 0.14 / 0.29: the gate turned the drift into a timed
  entry); 3x slippage 10Y +0.256. **Thin:** 3Y 106 trades, the 10% chosen on these data (ledger), one bet with the other gold longs.
- **xauusd_h4_donchian@v8** (the sibling rule: v7's +10% gate with a 1.5R target; proven 2026-10-19): 3Y +0.51 ±0.19 on 112, 5Y +0.51 ±0.18
  on 117, 10Y +0.34 ±0.15 on 189; direction and **timing placebo p 0.001 / 0.001**, 3x slippage 10Y +0.332. On the demo. **One bet with
  breakout_ema v4: the Book's marginal test -0.33 se** (it adds nothing beside its sibling).

**Where we stand (2026-10-19):** seven proven, but the Book (results/BOOK.md) says the gold longs are one bet: the next proven strategies must not move with gold and NAS100 (tokyo +1.63 se, supertrend +2.23 se are what diversify). 2026-10-18: six proven; **the strength law (K-trends-011) turned a drift candidate into a proven timed entry** (xauusd_h4_breakout_ema v3), and its other end shows at the open: index_orb earns nothing in quiet years (K-trends-013). 2026-10-16: **golden_master v10 is a drift candidate, not proven**: on one unit its timing p is 0.046 (5Y) but 0.085 (10Y), so its 10-year edge is the uptrend its filters allow, not the MACD trigger (the level-stop placebo had flattered it, p 0.001); five proven (index_orb, supertrend, ger40_h1_dual_ma_long_trend, keltner_breakout: thin,
tokyo_fix_gotobi: thin; only tokyo beats luck across the library, results/COMPARE.md) plus two gold drift candidates; the gold longs are one bet (they all lost in 2020-22). The Lab imports the free agents' drafts by itself: two of ~60 survived (the gold H4 breakouts), the rest are
archived or with the Inventor. Gold and NAS100 trends carry nearly every result of 2023-26; the 10Y decides.
Every improvement that worked is in knowledge/worked.md → Improvements that worked.

## Last runs
- Executor (Sonnet 5.5) · 2026-10-21 17:20 UTC · Lab not checked (Keeper's) · day plan: tokyo v6/v7 and coin rotation v1 still unanswered (4 of 6 sent), nothing to build; inbox empty, 6 topics waiting, 0 on the 3-day list; one stale line cut from For the Executor · waits on tokyo v6/v7 and coin rotation v1
- Developer (Opus 5.5) · 2026-10-21 14:30 UTC · Find the shared state behind the nightly test reds (T-188): done · the reds were the Lab container's own LAB_MODE=vps and /harvester leaking into tests (tests/conftest.py now hides them), a real Sleep-button bug on newer FastAPI (the panel woke the PC instead), and a clock-bound top-up test; reproduced both nightly reds under a simulated Lab env, full suite green there (2556 passed) · left: the Keeper reads the next nightly (T-194)
- Executor (Sonnet 5.5) · 2026-10-21 12:20 UTC · Lab not checked (Keeper's) · day plan: nothing new (tokyo v6/v7 unanswered, 4 of 6 sent); inbox empty; 3-day list not run (tools install timed out) · waits on tokyo v6/v7
- Keeper (Haiku 5.5) · 2026-10-21 10:50 UTC · broken: the harvester's free model gives no answer after one restart (login works per auth_status; the choice of model is the owner's) · T-184 and T-191 checked and done, T-193 part-checked (dashboard version open); the nightly reds stay with T-188; left the harvester and the bar top-up warnings for the Executor
- Executor (Sonnet 5.5) · 2026-10-21 07:10 UTC · Lab not checked (Keeper's) · day plan: coin rotation dead (archived), xrp band sweep answered no v2, tokyo v6/v7 waiting (4 of 6 sent); inbox 17 old files cleaned (2 topics added); 0 on the 3-day list; plan status now counts archived files · waits on tokyo v6/v7
- Researcher (Sonnet 5.5) · 2026-10-21 05:00 UTC · fear eases 23 → 27 (plain fear), Europe's French-fiscal risk and the 28-30 Oct central banks; K-mass-009 first job undecided (2 of 3 right sign, all intervals overlap) → retest job law-fear-trend-regime-2; Book law updated from v3 (demo book proven vs placebo; hrp only for the wide book)
- Developer (Opus 5.5) · 2026-10-21 02:30 UTC · The Book, part 6 (direction 11, a panel card): done, direction 11 fully built · research/book.py `card` reads results/data/book.csv back; lab_pages `book_card` (CALLS, the lab-api too); the Strategies page's Book card (partials/book_card.html); tests/unit/test_book.py (+2), tests/dashboard (+1, the wire list), the full suite (1 red: the known helper-panel test, T-188, red on main too); checked by eye at desktop and phone width on today's book.csv · left: the Keeper's check T-193
- Executor (Sonnet 5.5) · 2026-10-21 01:10 UTC · Lab not checked (Keeper's) · day plan: tokyo v6 + v7, crypto_coin_rotation v1, xrp band-width sweep built (4 of 6 sent); inbox 1 file cleaned (Rotator merged into bet 2, 1 topic added); 0 on the 3-day list · waits on the Lab's three answers
- Inventor (Opus 5.5) · 2026-10-20 23:10 UTC · the plan: 3 bets, budget 6 (tokyo every weekday v6 + control v7; invention crypto_coin_rotation v1; xrp wide band-width sweep) · read: all four bets dead or answered (strength gate on coins: too few trades; nikkei fix, letf big day rejected); the fear filter (law-fear-trend-regime) helps no demo trend; the Book: gold breakouts lower it beside each other
- Developer (Opus 5.5) · 2026-10-20 14:40 UTC · The Book, part 5 (direction 11, the book's exam): done · research/book.py `exam`: demo and wide books at equal swing and hrp, placebo (1,000 random-sign books, beat ≥ 95%), worst drawdown peak → recovery in days, the score in 2018 / 2020-22; BOOK.md section, book.csv `exam` rows, book v3; tests/unit/test_book.py (+4) and every test the change reaches · left: the Lab's first v3 report (Haiku check T-191), the Researcher's hrp decision, then part 6 (a panel card)
- Executor (Sonnet 5.5) · 2026-10-20 17:10 UTC · Lab not checked (Keeper's) · day plan: all bets answered, nothing to build (3 of 12 sent); inbox 7 files cleaned (3 topics added), quarter_hour_boundary_reversal archived; 0 on the 3-day list; T-175 closed · waits on the Inventor's next plan
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-21 (Inventor, Opus 5.5) · budget 6 · Sent: 4 of 6
Every new family/version: `{enabled: false}  # under test` in control/portfolio.yaml, `tradelab validate` clean (no W_ONE_CHANGE / W_SAME_MARKETS); jobs copy the fields below exactly. Budget low on purpose: the queue is empty, but the Book says breadth (new kinds of edge), not more variants.
**The Book's lesson (results/BOOK.md):** no candidate raises the demo book by 1.3 se; tokyo (+2.36) and supertrend (+2.55) diversify most; the two gold breakouts lower it beside each other (donchian v8 -0.43, breakout_ema v4 -0.82: one bet, a Book decision for the Researcher). Tonight: grow the FX flow edge, and a crypto edge that isn't gold's trend.
### Bet 1 · Tokyo's fix every weekday, not only gotobi days (directions 1, 11)
Why: the 09:55 JST fix is set every business day; importers settle mostly on gotobi days, but dealers' fix risk and the post-fix unwind exist daily. tokyo-fix-each-day showed every gotobi day pays but the 10th; the other ~15 days a month were never tested. 5x the trades at a smaller edge can raise the swing score (√n), and tokyo is the book's diversifier. Not a repeat: fx_post_fix_drift was London's fix; tokyo_fix_runup_long was long into the fix.
- build now: strategies/tokyo_fix_gotobi/v6.tsf.yaml = v5 with the filter `gotobi_or_monthend` removed (every weekday); lineage parent v5, changes `[{path: filters.gotobi_or_monthend, from: "gotobi days and the month's last business day", to: "removed: every weekday"}]`.
- build now: strategies/tokyo_fix_gotobi/v7.tsf.yaml = v5 with the filter renamed `not_gotobi` and its `when` wrapped in `not ( … )` (the same expression inside): the control, the other days alone; changes `[{path: filters.gotobi_or_monthend, from: "gotobi days and the month's last business day", to: "only the other weekdays (control)"}]`; portfolio comment `# under test: control for v6, never the demo`.
- when v6 answers: score above v5 on 3Y and 5Y, ≥ 100 trades each → the Lab's placebo / stress and switch decide; log it, For the Inventor. Below v5 → read v7.
- when v7 answers: its 10Y interval above 0 on ≥ 100 trades → For the Inventor ("the fix pays every day, less": a separate daily family for the Book is my call). 10Y interval touching or below 0 → the gotobi days are the mechanism: one line under K-fx-001 in knowledge/worked.md ("the other weekdays earn <v7's 10Y R/tr> on <N>: the gotobi settlement is the edge"); stop.
· 01:10 Executor: built strategies/tokyo_fix_gotobi/v6 and v7 (validate clean; portfolio pin stays v5; 2 sent).
### Bet 2 · Invention: the strongest coin, held half a week (directions 2, 11)
Why: coin returns have short-horizon cross-sectional momentum (Liu, Tsyvinski & Wu 2022, Journal of Finance, "Common risk factors in cryptocurrency": 1-4 week winners keep winning): retail attention herds into the coin that just ran, and shorting coins is costly, so it isn't arbitraged away. It is a crypto edge the gold longs don't hold. Not a repeat: crypto_multi_lookback_trend and crypto_donchian_trend time each coin alone; gold_btc_dual_mom's BTC leg lost (10Y -0.007 on 238) against gold, not against other coins.
- build now: strategies/crypto_coin_rotation/v1.tsf.yaml (meta.lineage.origin: lab, tags [invented, momentum, rotation, crypto]; the form of strategies/gold_btc_dual_mom/v1): symbols [BTCUSD, ETHUSD, XRPUSD] (SOL and XMR start 2021 / 2024: their NaN would block the early years), timeframes [H4], context [D1]; session timezone UTC, all seven days, window 00:00-23:59, max_hold 100h, flatten before_weekend false; params `mom_bars: 84` (two weeks of H4), `sl_atr: 6.0`; indicators `atr: {fn: atr, length: 14}`, `mom_self: {fn: roc, length: $mom_bars}`, `mom_btc` / `mom_eth` / `mom_xrp`: `{fn: roc, length: $mom_bars, symbol: BTCUSD | ETHUSD | XRPUSD}`; open long trigger `weekday_in(mon, thu) and hour_of_day() == 0 and mom_self > 0 and mom_self >= max(mom_btc, mom_eth, mom_xrp)`, market order, max_per_day 1, one_position; close: stop_loss atr $sl_atr, exit_when long `weekday_in(sun, wed) and hour_of_day() == 20` (every holding is one trade, re-entered at the rebalance when still top); tune `mom_bars` choices [42, 84, 168] (role entry). The dry run must show entries on Mondays and Thursdays only; if the engine stamps H4 bars so that 0 / 20 miss, shift both hours by 4, nothing else.
- when it answers: 3Y, 5Y and 10Y intervals above 0 on ≥ 100 trades → the Lab's placebo (the timing p ≤ 0.05 on 5Y and 10Y is the proof: the anytime entries hold any coin any half-week) → For the Inventor, noting the Trader can't trade `symbol:` reads yet (For the Developer, 2nd item). Mean above 0 on every period but an interval touching 0 → control/jobs/coin-rotation-lookback.yaml: `job: sweep`, strategies [crypto_coin_rotation@v1], periods [3Y, 5Y, 10Y], params `{mom_bars: [42, 84, 168]}` → a value with ≥ 100 trades on 3Y and a score above 84's on 3Y and 5Y → v2 = v1 + that mom_bars; else stop. 10Y total ≤ 0 → dead, failed.md: "the strongest coin doesn't keep winning half-weekly after our costs and swaps".
· 07:10 Executor: the Lab archived v1 (3Y -0.058R on 181, 10Y -11.2R on 339, total <= 0) → dead by the rule, no job; failed.md has the line.
· 01:10 Executor: built strategies/crypto_coin_rotation/v1 (validate clean, W_OTHER_SYMBOL: Lab-only; hour_of_day() reads the bar CLOSE's hour, so the H4 bar closing 00:00 opens Mon/Thu 00:00 and exits at the 20:00 open: no shift needed; 1 sent).
### Bet 3 · The coins' daily band break, a narrower band (directions 2, 11)
Why: xrp_d1_bb_breakout_wide is the Book's best candidate (+1.24 se; 10Y +0.245 [+0.04, +0.45] on 235) but 3Y and 5Y intervals touch 0 on 111 / 154 trades; yesterday's strength gate cut it to ~60. A narrower band breaks more often (more trades, the √n the interval needs); the source's 2.2 is inside the tune range [1.8 … 2.5].
- build now: control/jobs/xrp-wide-band-width.yaml: `job: sweep`, question "Does a narrower daily Bollinger band (1.8 / 2.0) give the coins' breakout the trades its 3Y and 5Y intervals need?", strategies [xrp_d1_bb_breakout_wide@v1], periods [3Y, 5Y, 10Y], params `{bb_mult: [1.8, 2.0, 2.2]}`.
- when it answers: a value with a score above 2.2's on 3Y, 5Y and 10Y and ≥ 100 trades on 3Y → xrp_d1_bb_breakout_wide/v2 = v1 + `bb_mult` that value → the Lab's tests decide; a pass → For the Inventor (a demo candidate for the Book). None → stop, one Done line; v1 stays a candidate (the Lab's tests and the archive rule decide).
- when a v2 answers: score above v1 on 3Y and 5Y → its placebo / stress decide; below → dead, failed.md: "a narrower band doesn't sharpen the coins' daily break".
· 01:10 Executor: built control/jobs/xrp-wide-band-width.yaml (1 sent).
· 07:10 Executor read it: no value beats 2.2 on 3Y, 5Y and 10Y (1.8: score 1.41 / 1.47 / 1.84 vs 1.39 / 1.62 / 1.97; 2.0 lower on 3Y) → the rule says stop, no v2; v1 stays a candidate.
### Also today (no budget)
- The 7-day list (SINCE.md: crypto_multi_lookback_trend, crypto_weekend_monday_continuation_f, ftse_rebalance_auction_short and _wide, fx_carry_calm …): no versions, no `# iterating`; the archive rule decides.
- gold_btc_dual_mom v1 (harvested): its gold leg carries it (10Y +0.111 on 171), BTC leg ~0; another gold long, one bet with the breakouts: no version from me; the Lab's tests and the survivor review decide.

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and the Researcher's proven laws that could trade (`(Researcher)` lines, RESEARCHER.md 3), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.

## For the Executor

Handoffs from the Inventor (an Executor task it saw undone), at most 3 lines each; the Executor removes what it did.
- (Keeper 2026-10-21 10:50) Free research still gives no answer: `harvester_ping` NO ANSWER before and after one restart (the 10-20 and 10-18 lines about an expired key are out of date: `auth_status` 10:29 says the OpenCode login works, no login failure in the log, so the free model is slow or down). Topics time out ("gave no result (timeout)", 09:39 UTC); failed twice: book-diversifiers-fx-rates-commodity-trend-after-costs, strong-year-trend-gate-time-series-momentum-evidence, repo-strategy-search-overfitting-controls, tokyo-fix-usdjpy-daily-flow-evidence-beyond-gotobi. The choice of free model is the owner's.
- (Keeper 2026-10-21 10:50) Bar top-up: four warnings at 04:16 UTC, `HTTP 503: BLOCKED_PAYLOAD_TYPE: You are being rate limited` (GBPUSD, GER40, JP225, NAS100; research log). Bars stay fresh (doctor passes); watch whether it repeats. PLAN.md was 203 lines without the Day plan (limit 200): the Keeper cut its oldest Done block (2026-10-18 23:10, the dead items are in knowledge/failed.md and git).
- (Researcher 2026-10-21) Book verdict: the Book's exam keeps the demo book at equal swing (+8.09, placebo p 0.001; hrp +7.44 is lower) and gives hrp only to the wide book (worst fall 66 → 37 sd). The two gold breakouts (xauusd_h4_donchian@v8 -0.43 se, xauusd_h4_breakout_ema@v4 -0.82) lower the demo book beside each other: one bet; keep both trading, but size them as one cluster (control/sizing.yaml) if the risk book's cap does not already, and say so in the report.
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.
- Keeper (2026-10-15 22:25 UTC): the six filed discovered formations are all needs_more_data and their shape charts are missing from main (T-163, Opus 2); the keltner v6 rows now exist in results/data/backtests.csv (that part is out of date; there is no v8 file).

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Developer) The mood on the Trader: the `sentiment` indicator is unknown there (its image has no results/), so a mood rule
  that proves out can't trade; it needs the daily reading in the bundle or the Trader's own read (a new data source for the
  Trader: IDEAS.md first). Only worth it once a mood formation or filter passes.
- (Developer) Other symbols on the Trader: a rule reading `close@XAGUSD` / `symbol:` backtests now, but the Trader's tracks
  stay NOT_EVALUATED (its feed loads one symbol; trading.py drops the "XAGUSD:H1" keys). Needs the feed to load them and the
  bar closes to line up across symbols. Only worth it once such a rule proves out.

## Inventions

The Inventor's current work (INVENTOR.md, tasks 2 and 3): each idea with its hypothesis and mechanism, its test,
what would prove or kill it, then `· <date>: <what was done, what's left>`; a strategy that works in every period is
marked `works:`. A family still being worked on has `# iterating: <why>` on its control/portfolio.yaml line.

1. **works: supertrend_ema200_trend.** BTCUSD, XAUUSD; **v13 (the 12-month gate at ±10%) on the demo**, 3.70 / 3.71 / 3.94, its shorts pay
   (10Y +0.288 on 129); the Book's best diversifier (+2.23 se). Dead: entry filters, break-evens, other bands, calm vol, new markets, v12,
   v14 (vol gate), other stops (2-5 ATR, 10-19). **Lesson: a filter wins only when it removes ~0 or losing trades.**
2. **works: index_orb.** **v5 (skip quiet years, K-trends-013) on the demo**, 1.50 / 2.19 / 3.21; cost-fragile (break-even ~2-3 points;
   the demo's measured NAS100 slippage is far above it: direction 10). Dead: entry filters, premarket trend, v3, v4, other opens (even in
   strong years).
7. **works: the gold H4 breakouts** (harvested: xauusd_h4_breakout_ema, xauusd_h4_donchian; long gold above the EMA 200 on an H4 20-bar high).
   The year > +10% gate made the drift a timed entry (v3 proven 10-18), the 1.5R target raised both (breakout_ema v4, **donchian v8 proven
   10-19**); dead: v2-v5 filters, new markets, expanding vol, the vol gate. **One bet** (Book -0.33 se): no more gold-long versions.
9. **candidate, the drift: golden_master** (harvested; XAUUSD H1 MACD-below-zero pullback above the EMA 200, long only). v7
   (break-even 1.5R, 4R) 2.67 / 2.47 / 1.17; lost: v2, v3, v5, v6, v8, v9, other markets, M30, H4, levels, break-evens. **v10** (+ the
   D1 SMA 200 gate) 3Y +0.43 ±0.27 on 141, 5Y +0.36 ±0.23, 10Y +0.18 ±0.17 on 311, score 2.54 / 2.50 / 1.68 (no switch).
   · 2026-10-16 11:40: timing on one unit p 0.046 (5Y) / **0.085 (10Y)**: the drift, not proven; new markets lose (10Y -0.138 on 1,580).
10. **promising: crypto_donchian_trend** (harvested; BTCUSD, ETHUSD H4, the D1 20-day breakout): v2 (the paper's mid exit)
   10Y +0.54 ±0.39 on 126, < 100 trades on 3Y/5Y; v3 (10-day) worse. Two coins can't reach 100: waits for a wider idea.
   · 2026-10-17: **v4 dead** (v2 + a gated mirror short): 1.53 / 1.52 / 1.70 vs v2 1.39 / 1.80 / 2.20, its 37 shorts ~-0.35R (K-trends-010).
   New markets were answered 2026-10-11 (v1 on 6: 10Y +0.20 ±0.26): no road to 100 trades; it waits for a wider idea.
12. **works: ger40_h1_dual_ma_long_trend** (proven 2026-10-12; the trend at the cash close, Lou, Polk & Skouras 2019). GER40 H1
   only; **v6 (260-point target) on the demo**, 3.57 / 3.03 / 3.01; v2-v5 below v1; calm cuts and v7 (the 12-month gate: 3.57 / 3.35 /
   2.84, the cut trades earn +0.073) no switch. A broken 3-touch level before the close +0.375R on 131 (10Y) but 65 on 5Y: read later.
14. **works: keltner_breakout** (harvested; long on a close above the upper Keltner band, out below its mid-line). v3 proven; v6
   (2.5 band) on the demo. Lost or no help: v2, v5, v7 / v10 (mirror shorts), new markets, length, trend filters, M30, levels, break-evens,
   stops, vol regime, mood and dollar gates, other bands; oil loses (dropping it is selection: refused). **v9 (+ the 12-month gate) 3.13 /
   2.68 / 2.98**, every test passed; v11 (+25%) 3.46 / 3.41 / 3.71, v12 (+ the month up) 3.64 / 3.27 / 3.31. · 2026-10-18: **v13 (the gate in
   vol units, removed -0.109 on 491) 3.24 / 3.21 / 3.87**, above v9 on every period: its placebo and the Lab's switch decide; 0.75 vol is
   no better (trend-volk-fine: 3.31 / 3.66 on 5Y / 10Y).
16. **keltner_d1_trend** (2026-10-15, invented, direction 2): an H4 close above the daily Keltner band (20, 2 ATR), out at the daily
   mid-line, 8 markets; the trend funds' daily systems buy for days. **promising**: v1 3Y +0.29 ±0.25 (131), 5Y +0.28 ±0.20, 10Y
   +0.12 ±0.13 (377); trigger real (timing p 0.002 / 0.003). v2 (1.5 band), v3 (the gate: lower 5Y), 2.5/3.0 bands (< 100 on 3Y) no.
   · 2026-10-17: **v4 dead** (gated mirror short: its 112 shorts ~-0.17R): the evidence of 27. Its regime job (refused: name clash) runs again.
18. **works: tokyo_fix_gotobi** (proven 2026-10-15). Dead: v2, v4 (40 min), v3 mixed, long into the fix; every day pays but the 10th
   (no version: picking days). **v5 (30-pip stop) above v1 on every score (3.63 / 4.60 / 3.79 vs 3.33 / 4.41 / 3.35)**, placebo and
   3x pass, **pinned on the demo 2026-10-20** (its timing p 1.000 is "not measurable").
   · 2026-10-21: v6 (every weekday) and its control v7 (the other weekdays only): is the fix's unwind daily, or the gotobi settlement?
26. **The 12-month gate as a law of our trend rules** (2026-10-17, K-trends-009 / -011; directions 1, 9 part 3): entries against the year's
   return earn ~0, and the edge grows with the move. Dead: new markets (even in strong years), gold-dollar and dip-resume gates, other
   lookbacks; pullback rules (golden_master, ger40, keltner_d1) want moderate years. Kept: the gold breakouts (+10%: v7, v3 proven),
   nas100_macd_session (v3 % gate, **v4** vol gate: removed 10Y -0.118 on 165). · 2026-10-18: index_orb's exception is the quiet year
   (K-trends-013); job **year-strength-flow-trades** asks whether tokyo and the GER40 close share it. **New: the month turn (K-trends-014)**:
   formations cta_month_turn_strong_year and its mid-month control (do the monthly trend books add on the turn in a strong year, or is it
   the drift?). Baselines: **`mom12v`** (hold while the year is up > 0.5 vol): direction 9 compares the gate with plain holding.

27. **crypto_coin_rotation** (2026-10-21, invented, directions 2, 11): twice a week hold the coin (BTC, ETH, XRP) with the highest
   positive two-week return (Liu, Tsyvinski & Wu 2022: coins' 1-4 week cross-sectional momentum; retail attention herds, shorting is costly).
   Proof: every period's interval above 0 on ≥ 100 trades and the timing placebo; the Trader needs `symbol:` reads before it can trade.

## Waiting for the Lab

- (Executor 2026-10-21 01:10) sent: tokyo_fix_gotobi v6 and v7 backfills, crypto_coin_rotation v1 backfill, xrp-wide-band-width.
- (Executor 2026-10-20 09:10) nothing sent this run; the day plan's three tests all answered.
- (Executor 2026-10-19 07:40) sent (v8 answered 17:10, on the demo): wide-breakouts-year-strength-apex and -concretum (the first was refused at 360 runs).
- (Executor 2026-10-19 01:40) sent: xauusd_h4_breakout_ema v4 backfill, donchian-v7-target, placebo/stress-keltner-v13, wide-breakouts-year-strength, strong_year_pdl_reclaim, supertrend-v13-stop.

## Research plan

The Executor alone keeps the free agents' topics full (EXECUTOR.md task 5: topics chosen from this plan's bets, directions and builds); the Inventor's own questions (`for: inventor`)
go on top; the owner's (`for: owner`) are saved in TODO.md → For you.
- **Now:** the strategy databases (TradingView, MQL5, cTrader, ProRealCode, QuantConnect; ProRealCode gave the first
  proven harvest, ger40_h1_dual_ma_long_trend: scan it deeper for index rules), economics effects with a reason and a size.
- **Sent 2026-10-15 (Keeper):** method-shuffled-paths-robustness-test (direction 6: T-82), method-many-rules-false-discovery-control (direction 8: which scan lines are luck), method-correlated-drift-bets-risk-budget (direction 9 part 3), slow-trend-monthly-rebalance-after-costs (direction 2), levels-close-confirmed-break-and-flip-evidence (direction 3). The five failed topics of 2026-10-13 are still listed for the Executor.
- **Next:** a platform that yields a strategy surviving our backfill gets a deeper second scan; an economics
  effect larger than our costs out of sample becomes a formation with its knowledge rule.

## Directions (the Inventor's: pick the top one that isn't waiting)

1. **Evolve the two proven strategies** (task 2): one change per version, the kinds that worked first (the next
   timeframe up must agree), then exits, cost robustness, filters; research-job sweeps for one parameter.
2. **Slow, low-turnover designs** (owner, 2026-10-06: H1 to monthly welcome): fewer, larger moves that costs can't
   eat; skip the expensive hours (rollover, news minutes).
3. **Levels, v2: the lifecycle** (direction 1 since 2026-10-06): touches and youth (Chung & Bellotti), a
   close-confirmed break that flips or expires a level; a formation before any strategy (v1 failed everywhere).
4. **Fibonacci retracements**: **closed 2026-10-16** (61.8% bounce -0.03R excess on 16,949 events, its 70% control the same, the deep
   continuation and the reaction before it: the number carries nothing).
5. **Other session opens for index_orb's idea**: closed (every open tried failed) unless a new reason appears.
6. **Evolve the evolver**: the climb replaced the search (T-69, 2026-10-09); read its first chains in
   results/EVOLUTIONS.md; next: a "jump" variant to the level the MFE hints point to if one-step moves are too slow,
   and the shuffled-paths test (T-82).
7. **GitHub repos for the technical side** (owner, 2026-10-05): research/REPOS.md, scanned by `repo-*` topics.
8. **Formation discovery** (owner-approved 2026-10-09, I-021): parts 1-4 done 2026-10-12/13 (the scan, the `shape`
   candidates, their test: 10 rejected; the 16 Formationer symbols on H1/H4, paced; results/formations/discover/INDEX.md).
   Next: take out the lines that stop paying (each costs ~10-24 BH trials).

9. **Long-term investing: its own research section** (owner, 2026-10-12): if holding gold long is among the best
   investments of the decade, do it. Drift strategies (gold breakouts, buy-and-hold, slow long-only trend rules) get
   their own track, on one yardstick with the day-trading ones (swing score + worst drawdown, I-024). Parts: (1)
   baselines (**done 2026-10-12**: results/BASELINES.md: hold, `sma200`, `mom12` per symbol, 3Y/5Y/10Y after costs and
   swaps); (2) one comparison page (**done 2026-10-14**: results/COMPARE.md: each long-only version per track against
   holding its symbol, every version against its random entries); (3) risks: drift bets fail together, size them as one bet, test the years the trend fell (**started 2026-10-15**: Inventions 17); **the risk book** (results/RISK.md, 2026-10-15) measures who is one bet and sizes the demo by itself; (4) the verdict
   for the owner: does a long-term book beat the day-trading one per unit of swing, in what share. Not counted in the
   10 proven (I-023) until the owner says how the two books are scored.
10. **The Execution Lab** (owner-chosen 2026-10-15, IDEAS.md D-03; the Developer's): pay less for the same signals (2026-10-18: **a limit at the signal lost to the market entry on all five demo versions**: market entries stay, part 4 waits for a reason): (1) measured costs (T-157 **done 2026-10-16**: results/COSTS.md nightly; NAS100's
   demo slippage is ~10x the model, job index-orb-v2-measured-slippage), (2) limit entries in the backtester (T-158 **done 2026-10-17**: `order: {type: limit, offset_ticks, wait_bars, then}`, a trade-through fills), (3, 5) the execution job and results/EXECUTION.md (T-159 **done 2026-10-18**: `job: execution`, five jobs for the demo versions; T-173 reads them), (4) the Trader (T-160, once a best entry is switched in).
11. **The Book: strategies judged and sized as one portfolio** (owner-chosen 2026-10-18, IDEAS.md D-01; **managed by the Researcher**, built by the Developer):
   (1) daily R streams of every candidate version (results/data/daily_r.csv); (2) the map: correlation and clusters over 10Y and in
   the bad years, results/BOOK.md; (3) the marginal test: a candidate is worth trading when it raises the book's swing score at
   equal swing (paired, with its standard error), `decide.book_marginal`; (4) allocation: hierarchical risk parity or equal risk
   contribution inside the owner's caps, a cluster capped like one strategy, through control/sizing.yaml; (5) the book's own exam
   (its placebo, worst drawdown in days, the years the trend fell); (6) a panel card. State: **parts 1-2 done 2026-10-18** (research/book.py, `tradelab book`: results/data/daily_r.csv,
   results/BOOK.md, daily; the Keeper checks the first one, T-184); **part 3 done 2026-10-19** (the marginal test `decide.book_marginal`: BOOK.md → The marginal test, each candidate against the demo book and each demo member leave-one-out, ranked by the gain in se with BH over the batch; the Keeper checks the first, T-189); **part 4 done 2026-10-20** (allocation: hierarchical risk parity in the risk book, `hrp`, each one-bet cluster capped at one strategy's swing; control/sizing.yaml applies it when the demo verdict says `hrp`; today's verdict stays equal_swing: hrp's drawdown on the unseen half is larger; the Keeper checks, T-190); **part 5 done 2026-10-20** (the book's exam: BOOK.md → The book's exam, the demo and wide books at equal swing and hrp: placebo of 1,000 random-sign books, worst drawdown peak → recovery in days, the score in 2018 and 2020-22; the Keeper checks, T-191; the Researcher decides from it whether hrp replaces equal swing); **part 6 done 2026-10-21** (the panel's Book card on the Strategies page: the books and their exam, who raises the demo book, who is one bet, every member; the Keeper checks, T-193): **all six parts built**; what's next is the Researcher's (For the Developer, when a new part is needed).

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-21 14:30 · Fixed: the nightly test reds (T-188): tests no longer see the Lab container's environment; the panel's Sleep this PC buttons sleep again (they woke the PC on newer FastAPI).
- 2026-10-21 02:30 · Built: the Book's panel card (direction 11 part 6): the Strategies page shows the demo and wide books, their exam, who raises the demo book and who is one bet; direction 11's six parts are built.
- 2026-10-20 23:10 · Dead: the fear-regime filter on supertrend v13, keltner v13 and index_orb v5 (every +fear40 / +calm50 scores below base: the Researcher's K-mass-009). No version for the 7-day list (the archive rule decides) or gold_btc_dual_mom (a gold long: one bet).
- 2026-10-20 14:40 · Built: the book's exam (direction 11 part 5): results/BOOK.md shows the demo and wide books' placebo, worst drawdown in days and score in the years the trend fell, at equal swing and hrp; the Researcher decides hrp from it.
- 2026-10-20 07:10 · Dead: the strength gate on the coins' daily breaks (no gate keeps ≥ 100 trades on 3Y / 5Y), nikkei_tokyo_fix_dip and letf_big_day_close (both rejected).
- 2026-10-20 02:30 · Built: the Book's allocation (direction 11 part 4): hierarchical risk parity with each one-bet cluster capped, in the risk book and control/sizing.yaml; the demo stays at equal swing until hrp wins out of sample.
- 2026-10-19 23:10 · **Proven: xauusd_h4_donchian v8 (7 of 10).** Dead: strong_year_pdl_reclaim (rejected, excess -0.01 R on 3,979), supertrend v13's stop sweep (3 ATR stays), apex / concretum and their _wide (the strength gate didn't clear 10Y). Kept: gold breakout v4 (1.5R), keltner v13, index_orb v5, supertrend v13 on the demo.
- 2026-10-19 14:40 · Built: the Book's marginal test (direction 11 part 3, `decide.book_marginal`): results/BOOK.md ranks who raises the demo book at equal swing; the Researcher reads it.
- 2026-10-19 02:30 · Built: the mood-history statistic (K-mass-007), `tradelab mood` (research/mood.py): the Researcher reads it.

