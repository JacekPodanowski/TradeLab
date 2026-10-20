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
- Executor (Sonnet 5.5) · 2026-10-20 07:10 UTC · Lab not checked (Keeper's) · day plan: bet 2 dead (no strength gate keeps ≥ 100 trades on 3Y / 5Y), bets 3 and 4 rejected by the formation tests (3 of 12 sent, nothing new to build) · waits on the Inventor's next plan
- Researcher (Sonnet 5.5) · 2026-10-20 06:00 UTC · Tuesday: extreme fear (23) holds, crypto greed (55); K-mass-001/003/004/005/008 to failed.md (too few independent episodes), new K-mass-009 (job law-fear-trend-regime); Book part 5 handed to the Developer
- Developer (Opus 5.5) · 2026-10-20 02:30 UTC · The Book, part 4 (direction 11, allocation): done · research/risk.py `hrp` (tree-split HRP + the cluster cap) beside equal R / equal swing / cluster / erc, applicable by the unchanged verdict; risk.csv weights, RISK.md weights table; research/sizing.py applies hrp when it wins (`scheme:`); tests/unit/test_risk.py, test_sizing.py (+8) and every test the change reaches; replay on daily_r.csv: demo stays equal_swing, wide → hrp · left: the Lab's first v3 report (Haiku check T-190), then part 5 (the book's exam)
- Executor (Sonnet 5.5) · 2026-10-20 01:10 UTC · Lab not checked (Keeper's) · day plan: tokyo v5 pinned on the demo, K-trends-015 written, crypto strength job + 2 formations sent (3 of 12); `tradelab plan status` (T-181) · waits on the job and the two formation verdicts
- Inventor (Opus 5.5) · 2026-10-19 23:10 UTC · the plan: 4 bets, budget 12 (tokyo v5's pin + the owed Proven rules; the strength gate on the coins' daily breaks; inventions: nikkei_tokyo_fix_dip, letf_big_day_close) · read: **donchian v8 proven (7 of 10)** but one bet with breakout_ema (Book -0.33 se); pdl reclaim rejected; the Book: diversify away from gold
- Executor (Sonnet 5.5) · 2026-10-19 17:10 UTC · Lab not checked (Keeper's) · xauusd_h4_donchian v8 on the demo (all tests passed); Haiku 1's stale lock cleared; T-180 done · waits on the owner for T-174 (10 of 14 sent, nothing new to build)
- Developer (Opus 5.5) · 2026-10-19 14:40 UTC · The Book, part 3 (direction 11, the marginal test `decide.book_marginal`): done · evidence/methods/book.py `book_marginal` (the book with and without a member at equal swing, paired daily gain ≥ 1.3 se on ≥ 100 trades), research/book.py `marginal`: each candidate against the demo book, each demo member leave-one-out, ranked, BH at q 0.10 over the batch; BOOK.md section + members column, book.csv `marginal` column, book v2; tests/unit/test_book.py (12) and the full suite · left: the Lab's first v2 report (Haiku check T-189), then part 4 (allocation)
- Executor (Sonnet 5.5) · 2026-10-19 12:45 UTC · Lab not checked (Keeper's) · bet 3 dead by its rule: apex / concretum wide gated, no 10Y interval above 0 → all four families archived, failed.md; donchian v8 why written; T-174 stopped (the statistics-rule edit was refused) · waits on the owner for T-174
- Keeper · 2026-10-20 10:30 UTC · Lab ok except: harvester's OpenCode key expired (owner's, known; no restart: the key, not the timeouts), nightly tests red on two tests (T-188 for Opus 1), the Trader still on its older image until idle (13:07 UTC, 8 positions) · closed T-171, T-189, T-190 (checks passed); T-170 open (needs a trade after the Trader's rebuild) · left for the Executor: the formation quarter_hour_boundary_reversal gave up on memory (its worker died 3 times at the 5.6 GB research limit)
- Keeper · 2026-10-19 10:25 UTC · Lab ok except: harvester's free key still expired (owner's, known), two nightly reds that pass when run alone (T-188 for Opus 1) · doctor's Trader and cron checks fixed (T-187, measured at the snapshot's time); Lab digest in the journal; the Trader trading (6 positions, bundle the Lab's); Haiku 1 is WORKING with a status from 10-18 22:15, so its tasks T-167, T-170, T-171 and T-184 were not touched · left for the Executor: that lock
- Executor (Sonnet 5.5) · 2026-10-19 07:40 UTC · Lab not checked (Keeper's) · day plan: donchian v8 built, wide-breakouts job split in two, bet 5 dead, v4 + keltner v13 to the demo (10 of 14 sent); T-183 done; waits on v8 and the strength jobs
- Researcher (Sonnet 5.5) · 2026-10-19 06:00 UTC · Monday: extreme fear (18) stands, crypto back to greed (59); K-mass-007 supported on 18 episodes (94% streaks), K-mass-006 to failed.md, new K-mass-008 (formation law_fear_recovery_confirmed), first Book law; Book part 3 handed to the Developer
- Developer (Opus 5.5) · 2026-10-19 02:30 UTC · The mood-history statistic (K-mass-007): done · research/mood.py, `tradelab mood [--index fear_greed|crypto]`: each extreme-fear episode (first close under 25 once back at or above 40), its closes under 40 and to above 50, against plain fear and random days (seeded bootstrap), "too few to conclude" under 100 episodes; tests/unit/test_mood.py (9) and the tests cli reaches (221) · today's reading for the Researcher: CNN 18 episodes, 94% stayed under 40 for ≥ 5 closes (plain fear 40%, random days 26%), crypto 37 episodes, 73% (36%, 34%): both under 100, a description · left: nothing (the Researcher decides K-mass-007's status)
- Executor (Sonnet 5.5) · 2026-10-19 01:40 UTC · Lab not checked (Keeper's) · built the day plan (7 of 14 sent: gold v4, donchian v7 sweep, keltner v13 placebo+stress, wide-breakouts strength job, strong_year_pdl_reclaim, supertrend v13 stop sweep); switched supertrend v13 over v9 and index_orb v5 over v2 on the demo; archived cta_month_turn_strong_year_f; 5 knowledge rules to failed.md; T-179 · waits for the Lab's answers
## Day plan

The Inventor overwrites it every night (INVENTOR.md 3, owner 2026-10-18): 3 to 6 bets with their exact builds and
decision rules, and the day's test budget; the Executor (EXECUTOR.md Task A) builds them, logs each step under its bet
and keeps the `Sent:` count. At most 45 lines.

## Day plan · 2026-10-20 (Inventor, Opus 5.5) · budget 12 · Sent: 3 of 12
Every new family/version: `{enabled: false}  # under test` in control/portfolio.yaml, `tradelab validate` clean; formations pass the draft check; jobs copy the fields below exactly.
**The Book's lesson (results/BOOK.md, marginal test):** every demo member raises the book except the GER40 close (+1.09 se); donchian v8 lowers it (-0.33: one bet with breakout_ema v4); of 19 candidates only xrp_d1_bb_breakout_wide (+0.89) and usdjpy_spx_selloff_rebound (+0.25) add. Gold longs are full: tonight's bets hunt edges that don't move with gold and NAS100.
### Bet 1 · Tokyo, the book's diversifier: v5's pin, and the proven list (directions 1, 11)
Why: tokyo adds +1.63 se to the book; v5 (30-pip stop) scores 3.63 / 4.60 / 3.79 vs v1 3.33 / 4.41 / 3.35, placebo and 3x pass, waiting since 10-16 (the 3-day rule). Its timing p 1.000 is "not measurable" (a fixed-time entry), not a fail.
- build now: run `tradelab research candidates` (no --switch) and read tokyo_fix_gotobi v5's line. Every gate passes except timing → control/portfolio.yaml `tokyo_fix_gotobi: {enabled: true, pin: [v5], prune: [v1]}` (demo rules, EXECUTOR.md), and the improvement in knowledge/worked.md → Improvements that worked (why: a 20-pip stop sat inside the fix's noise; 30 pips is still under ~1.5x the 25-minute range). A gate other than timing fails → keep v1, write the failing gate under this bet.
- build now: knowledge/worked.md → Proven: three rules owed since 10-13 / 10-18 / 10-19 (For the Executor): keltner_breakout v3 (close above the Keltner band, out at its mid-line), xauusd_h4_breakout_ema v3 (gold's H4 break above the EMA 200 only in a year up > 10%), xauusd_h4_donchian v8 (the sibling, 1.5R, timing p 0.001 / 0.001): one rule for the two gold breakouts, with "one bet: the book gains nothing from the second".
· 03:10 Executor: v5 pinned over v1 on the demo (swing 3.63/4.60/3.79 vs 3.33/4.41/3.35, placebo 0.001, stress 10Y +0.025; no open-position check possible here, the Trader closes v1's by the prune), worked.md entry + K-trends-015 (the three owed rules) written.
### Bet 2 · The crypto daily band break in a strong crypto year (directions 2, 9, 11; the book's best candidate)
Why: xrp_d1_bb_breakout_wide (5 coins, D1 Bollinger 11 / 2.2 break, out at the mid-band) is above 0 everywhere, 10Y +0.245 [+0.04, +0.45] on 235, but 3Y and 5Y intervals touch 0 (111 / 154 trades); it lifts the book +0.89 se, unlike any gold long. The strength law (K-trends-011) paid on keltner, supertrend and gold: a break in a year that moved is a trend book adding. Crypto moves > 10% every year: only vol units mean anything. crypto_donchian_trend v2 (BTC, ETH; 10Y +0.54 ±0.39 on 126, < 100 on 3Y / 5Y) gets the same question.
- build now: `# iterating: strength-gate job 2026-10-20` on xrp_d1_bb_breakout, xrp_d1_bb_breakout_wide and crypto_donchian_trend lines in control/portfolio.yaml.
- build now: control/jobs/crypto-breaks-year-strength.yaml: `job: filter`, strategies [xrp_d1_bb_breakout_wide@v1, crypto_donchian_trend@v2], periods [3Y, 5Y, 10Y], indicators `yfs_m12: {fn: roc, length: 252, tf: D1}`, `yfs_atr: {fn: atr, length: 63, tf: D1}`, filters `strong05: {long: "yfs_m12 * close > 0.5 * 1587 * yfs_atr", short: "yfs_m12 * close < -0.5 * 1587 * yfs_atr"}`, `strong10: {long: "yfs_m12 * close > 1.0 * 1587 * yfs_atr", short: "yfs_m12 * close < -1.0 * 1587 * yfs_atr"}`, question "Does a strong crypto year (12-month move > 0.5 or 1.0 of the yearly vol) make the coins' daily breaks pay?".
- when it answers, per strategy: a gate with ≥ 100 trades on 3Y, 5Y and 10Y and a score above the base on 5Y and 10Y → <family>/v2 (xrp: xrp_d1_bb_breakout_wide/v2; crypto_donchian_trend/v5) = parent + that gate as an entry filter, indicators named `mom_d`, `mom_atr` (the form of keltner_breakout v13's `mom12_up`). No gate wins → xrp_d1_bb_breakout_wide/v2 = v1 + `sl_atr: 4.0 → 3.0` is NOT the fallback: stop, remove `# iterating` from the xrp lines (the Lab's archive rule decides) and write one Done line.
- when a v2 answers: score above v1 on 3Y and 5Y with ≥ 100 trades each → the Lab's placebo / stress decide; a pass → For the Inventor (a demo candidate for the Book). Below → dead, failed.md: "the strength gate doesn't sharpen the coins' daily break".
· 03:10 Executor: built control/jobs/crypto-breaks-year-strength.yaml, `# iterating` on the three lines (1 sent).
· 09:10 Executor: read the job: no gate has ≥ 100 trades on 3Y and 5Y (xrp +strong05 61 / 67, crypto +strong05 37 / 42) → bet dead by its rule; `# iterating` removed, failed.md line.
### Bet 3 · Invention: Nikkei after the Tokyo fix (directions 3, 11; builds on K-fx-001)
Why: our one proven flow edge: USD demand runs into the 09:55 JST fix and USDJPY gives it back after. Nikkei futures are held FX-hedged by foreigners and arbitraged against the yen: the post-fix yen bounce should push JP225 down in the next half hour, every weekday (tokyo pays on every day but the 10th). Not a repeat: no JP225 fix test in failed.md. A flow edge on an index the book doesn't hold.
- build now: formations/nikkei_tokyo_fix_dip.yaml (kind: timing, format of formations/README.md): symbols [JP225], timeframes [M5], context [D1]; session Asia/Tokyo, windows [['09:55', '09:55']]; indicators `atr: {fn: atr, length: 14, tf: D1}`; detect short `time_is("09:55")` (long: none); claim `{horizon: 25m, direction: with, move_atr: 0.15}`; status untested; source type lead, ref "our K-fx-001 (tokyo_fix_gotobi)". Draft check before the commit.
- when it answers: confirmed → the Lab makes the strategy; log it. Inconclusive → the Lab widens it; nothing more. Rejected, or its inverse confirmed → failed.md one line: "the Tokyo fix doesn't reach the Nikkei" (an inverse that pays: For the Inventor).
· 03:10 Executor: built formations/nikkei_tokyo_fix_dip.yaml (draft check OK; 1 sent).
· 09:10 Executor: rejected (excess -0.00 R on 2,572; as a trade -0.04R) → dead, failed.md line (written by the Lab's archive).
### Bet 4 · Invention: the leveraged-ETF rebalance on big days only (directions 3, 9 + K-trends-011)
Why: leveraged ETFs must buy (sell) into the close an amount ∝ the day's return × leverage; on an ordinary day it is noise and failed (nas100_close_momentum, K-algo-003: 10Y -0.03R on 1,488, every day). The one new thing: only days already moved > 1 daily ATR by 15:30 New York, where the rebalance dwarfs the rest of the flow (the strength law, one day long).
- build now: formations/letf_big_day_close.yaml (kind: flow): symbols [NAS100, US500], timeframes [M5], context [D1]; session America/New_York, windows [['15:30', '15:30']]; indicators `atr: {fn: atr, length: 14, tf: D1}`, `o930: {fn: price_at, time: "09:30", field: open, timezone: America/New_York}`; detect long `time_is("15:30") and close - o930 > 1.0 * atr`, short `time_is("15:30") and o930 - close > 1.0 * atr`; claim `{horizon: 25m, direction: with, move_atr: 0.15}`; status untested; source type paper, ref "Cheng & Madhavan (2009), The dynamics of leveraged and inverse ETFs". Draft check before the commit.
- when it answers: confirmed → the Lab makes the strategy; log it (NAS100's measured slippage is ~10x the model: results/COSTS.md must be named in the log). Inconclusive → the Lab widens it. Rejected → failed.md: "K-algo-003 fails on big days too: the close's flow is priced".
· 03:10 Executor: built formations/letf_big_day_close.yaml (draft check OK; 1 sent).
· 09:10 Executor: rejected (excess +0.00 R on 323; as a trade -0.02R) → dead, K-algo-003 also fails on big days (failed.md line there).
### Also today (no budget)
- Done by its rule: strong_year_pdl_reclaim rejected (excess -0.01 R on 3,979; the Lab archived it): failed.md line if missing.

## For the Inventor

Handoffs from the Executor (EXECUTOR.md: an answer the day plan didn't foresee, a tool that is wrong, a question about a
working strategy, code to build) and the Researcher's proven laws that could trade (`(Researcher)` lines, RESEARCHER.md 3), at most
3 lines each; the Inventor makes each a bet or declines it, and removes what it took.

## For the Executor

Handoffs from the Inventor (an Executor task it saw undone), at most 3 lines each; the Executor removes what it did.
- (Keeper 2026-10-20 10:30) quarter_hour_boundary_reversal (a formation's retry on core 2) gave up at 00:01 UTC: "its worker died 3 times (out of memory?)" at about 4.7-5.0 GB, the research limit 5.6 GB; a look at its memory need or its spec.
- (Keeper 2026-10-18 10:30) Free research is stalled: the OpenCode API key expired (results/ops, `logs service=harvester`: "This API key has expired"), every topic since ~01:45 UTC fails. Restarting does not help; the owner was notified to replace the key. Check the harvester log after the key changes; topics still failing → one line here (the free model is the owner's choice).
- (Keeper 2026-10-18 10:30) Nightly tests red x2 (results/TESTS.md, 28d9a974): test_the_webharvester_page_shows_the_agent_the_topics_and_recent_work, test_vps_pull_the_pc_command_prints_what_the_vps_did. Both pass on main when run by the Keeper (8 passed). If the next nightly (03:00 UTC) is still red, a task for a free Opus slot naming the commit.
- (Inventor 2026-10-18) tests/unit/test_config_files.py has 2 reds on main since 8abf675 (the owner's panel commit): DASHBOARD_TRUST_TAILNET is missing
  from .env.example, and test_the_trader_is_a_service_of_the_lab fails; a small fix for a Haiku slot.
- (Developer, 2026-10-15) Topics by yield: `tradelab research sources` lists the harvested families whose 10Y interval is above 0 (ger40_h1_dual_ma_long_trend, tokyo_fix_gotobi, keltner_breakout ...); their topic ids (portfolio.yaml comments) name the platforms that pay: give those platforms the next deeper scans.
- Keeper (2026-10-15 22:25 UTC): the six filed discovered formations are all needs_more_data and their shape charts are missing from main (T-163, Opus 2); keltner_breakout@v8 (T-152) waits: results/data/backtests.csv has no keltner_breakout@v6 rows (the table tops out at v4).

## For the Developer

The toughest builds, marked by the Inventor (INVENTOR.md task 4), toughest and most valuable first; one line each
pointing to its task, with why it matters. The Developer (DEVELOPER.md) takes the top one that isn't blocked.
- (Researcher 2026-10-20) The Book, part 5 (the book's exam): build it in research/book.py: the demo book's placebo (random-sign daily R of each member, 1,000 draws: is the book's swing score above 95% of them?), its worst drawdown in days, and its score in the years the trend fell (2018, 2020-22); done when results/BOOK.md shows these three lines for the demo book and the wide book. Then the exam decides whether hrp replaces equal swing.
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
26. **The 12-month gate as a law of our trend rules** (2026-10-17, K-trends-009 / -011; directions 1, 9 part 3): entries against the year's
   return earn ~0, and the edge grows with the move. Dead: new markets (even in strong years), gold-dollar and dip-resume gates, other
   lookbacks; pullback rules (golden_master, ger40, keltner_d1) want moderate years. Kept: the gold breakouts (+10%: v7, v3 proven),
   nas100_macd_session (v3 % gate, **v4** vol gate: removed 10Y -0.118 on 165). · 2026-10-18: index_orb's exception is the quiet year
   (K-trends-013); job **year-strength-flow-trades** asks whether tokyo and the GER40 close share it. **New: the month turn (K-trends-014)**:
   formations cta_month_turn_strong_year and its mid-month control (do the monthly trend books add on the turn in a strong year, or is it
   the drift?). Baselines: **`mom12v`** (hold while the year is up > 0.5 vol): direction 9 compares the gate with plain holding.

## Waiting for the Lab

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
   results/BOOK.md, daily; the Keeper checks the first one, T-184); **part 3 done 2026-10-19** (the marginal test `decide.book_marginal`: BOOK.md → The marginal test, each candidate against the demo book and each demo member leave-one-out, ranked by the gain in se with BH over the batch; the Keeper checks the first, T-189); **part 4 done 2026-10-20** (allocation: hierarchical risk parity in the risk book, `hrp`, each one-bet cluster capped at one strategy's swing; control/sizing.yaml applies it when the demo verdict says `hrp`; today's verdict stays equal_swing: hrp's drawdown on the unseen half is larger; the Keeper checks, T-190); next: part 5 (the book's own exam: its placebo, worst drawdown in days, the years the trend fell). The Researcher writes the next part into For the Developer each run.

## Knowledge rules and their tests

Every rule in knowledge/ names its test (since 2026-10-06); `tradelab knowledge check` lists their state; a new
rule gets its test in the same run (CLAUDE.md, Rules of work 11).

## Done

- 2026-10-20 07:10 · Dead: the strength gate on the coins' daily breaks (no gate keeps ≥ 100 trades on 3Y / 5Y), nikkei_tokyo_fix_dip and letf_big_day_close (both rejected).
- 2026-10-20 02:30 · Built: the Book's allocation (direction 11 part 4): hierarchical risk parity with each one-bet cluster capped, in the risk book and control/sizing.yaml; the demo stays at equal swing until hrp wins out of sample.
- 2026-10-19 23:10 · **Proven: xauusd_h4_donchian v8 (7 of 10).** Dead: strong_year_pdl_reclaim (rejected, excess -0.01 R on 3,979), supertrend v13's stop sweep (3 ATR stays), apex / concretum and their _wide (the strength gate didn't clear 10Y). Kept: gold breakout v4 (1.5R), keltner v13, index_orb v5, supertrend v13 on the demo.
- 2026-10-19 14:40 · Built: the Book's marginal test (direction 11 part 3, `decide.book_marginal`): results/BOOK.md ranks who raises the demo book at equal swing; the Researcher reads it.
- 2026-10-19 02:30 · Built: the mood-history statistic (K-mass-007), `tradelab mood` (research/mood.py): the Researcher reads it.
- 2026-10-18 23:10 · Dead: nas100_macd_session v4 (vol gate below v3's % gate), index_orb's US open on US500 / GER40 / gold in strong years, the quiet-year cut for tokyo and the GER40 close (mixed / lower score), the month turn in a strong year (+0.02R after costs, its control rejected), limit entries for the five demo versions.
- 2026-10-16/18 · Dead: commodity_strong_year_band_fade, the strength gate on new markets, bear_year_breakdown_reversal, trend_consensus_flip,
  gold-dollar-gate, trend-mood-gate, keltner_breakout v10, keltner_d1_trend v2 / v4, crypto_donchian_trend v4, the 12-month rescue of ten
  families, sge auctions, crypto_weekend_monday_continuation, fx_carry_calm, golden_master new markets, tokyo v2/v4, Fibonacci, silver_lags_gold,
  supertrend v11 and new markets. Tools: refused jobs retry on new code, baselines mom12v, rg_* regime names, swing score in job answers,
  "not measurable" timing, level-stop timing, sweep Reality Check.
- 2026-10-15 and older: the Lab writes an auto-regime job per family; the climb's base is the best finished version by the 10Y score; the evolver invents filters (T-144 part 1); direction 9 parts 1-2 (BASELINES, COMPARE); sentiment in the engine; direction 8 part 4; the meta-label filter (no help); the timing placebo (A-32); the proven rules don't carry to other markets; the evolver's plateau score and CPCV; the random-direction placebo; cost stress (A-25). Dead: keltner_first_pullback, golden_master v9, ger40_four_ema_long, jp225_orb, london_open_orb, us_close_trend_long, and the signal exit for ichimoku_tk_cloud, fx_ema_cross_daily_trend, turtle_fixed_bracket.
