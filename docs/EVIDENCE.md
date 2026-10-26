# Evidence: how we decide what's real

**Status: built 2026-10-01** (T-16 to T-20; designed 2026-09-30 on the owner's direction). Code: `src/tradelab/evidence/`; numbers: `control/evidence.yaml`; tests: `tests/unit/test_evidence.py`.

Every "is this real?" decision in TradeLab goes through this system: a backfill cell worth more testing, an evolver finding, a confirmed formation, a new version for the demo, a promotion, a retirement, the holdout exam. The research must be **fast** (find good strategies and drop bad ones quickly) and the money must be **safe**. Professional research does both with a funnel: **loose early, where a mistake is cheap, strict late, where it costs**. The protection comes from counting every test and from checks on new data, not from one high confidence level.

## 1. What stays true everywhere

- **The unit is the episode:** trades are clustered by their UTC exit day, never counted as independent bars.
- **Always after costs, always in R.** Each effect is reported both in R and in SD units (R / the family's SD per trade), so strategies with big R swings are judged fairly.
- **Every test counts.** Every test ever run goes to the ledger (§5), including the ones that failed or were never acted on. Multiple-testing corrections use that full count.
- **Floors:** nothing is concluded from fewer than 100 trades, except retiring a loser (30 trades: stopping early is the safe direction).
- **The holdout stays sealed.** The last 6 months are opened only by the holdout exam, once per version, and every opening is recorded.

## 2. The three tiers

### Tier 1 · Screen: is it worth more testing?

- **For:** the backfill grid's "promising" cells, ranking research-job results, the evolver's first look at many candidates.
- **Default:** 80% confidence (one-sided), or ranking only; from 30 trades.
- **Method:** successive halving. Every candidate is tested on a short window, the best third goes on to a longer window, and so on. Compute goes to the promising ones.
- **Result:** "test further" or "drop", never a new version, never a trade.
- **Invert a clear loser** (I-012, T-22): `screen.invert` = AVOID (the 90% interval of E below 0, from 100 trades) and the flip still paying after the costs twice, −(the interval's top) − 2 × costs per trade ≥ `margin_r` (0.05R; owner's bounds 0 to 0.30). The analyzer runs it on every version's backtests (pooled over tracks, the longest period that holds all of them) and lists the passes (every version judged: `results/data/invert.csv`) in the BRIEF's `INVERT` line; `screen.invert_formation` lists formations whose event study clearly points the other way, until the Formationer's current study has judged them (it tests the inverse whenever the move against the claim passes `decide.formation`: [AI_TEAM.md → Formationer](AI_TEAM.md)). A pass means "write the inverted family and backtest it" (`tradelab strategy invert`), never a trade: the inverted family goes through the decide tier like any new version, and the flip counts as a variant tried in the parent's family.

### Tier 2 · Decide: do we act on it in research?

- **For:** an evolver finding, a confirmed formation, a new version going to the demo, the analyzer's FAV / AVOID verdicts.
- **Default:** **90% confidence**, meaning false-discovery rate q = 0.10 over every test in the family, from 100 trades.
- **Methods:**
  - the paired, day-clustered difference against the parent
  - the false-discovery rate over every test in the family: online FDR (LORD++) for the evolver, whose searches come as a stream; Benjamini–Hochberg for the formations and the analyzer's segments, which are tested as one batch
  - out of sample: improvement ≥ 0.05R, pooled and in at least 2 of 3 walk-forward folds (the `folds` step, T-15); then, in the evolver itself, a plateau (neighbours ≥ 70% of the finalist's E) and CPCV (the selection beats the parent on ≥ 60% of 5 purged paths; T-58, T-59, docs/EVOLUTION.md): extra rules, tighter only
  - neighbours positive
- **Result:** a new version trades on the demo. The demo is free, so it serves as the confirmation.
- **Settings:** this tier is easy to set (one block per gate in `control/evidence.yaml`) and **tunes itself** within the owner's bounds (§6): the evolver's FDR level α. The confidence level itself stays at 90% (your decision), so every interval in the reports keeps the same meaning.

### Tier 3 · Commit: do we bet on it?

- **For:** promoting a challenger to champion, retiring a version, the holdout exam, and later real money.
- **Methods:**
  - **Promote:** a sequential test on the demo trades at 90% (§4). It checks after every trade and stops as soon as the answer is clear, with a floor of 100 trades.
  - **Retire:** the same sequential test (E < 0 at 90%, from 30 trades), or drawdown ≤ −15R.
  - **Holdout exam:** E > 0 on the holdout, plus a Deflated Sharpe Ratio ≥ 0.95 and a Probability of Backtest Overfitting ≤ 0.20.
  - **Real money:** 95% and the owner's decision.
- **Never tunes itself.** Tier 3 is the anchor the self-tuning is measured against. Only the owner changes it.

## 3. Gates: every decision has a name

The code never hard-codes a threshold. Every decision point asks one named **gate**, and the gate's steps and numbers live in `control/evidence.yaml`:

```python
from tradelab.evidence import gate
v = gate("decide.evolver_finding").test(sample, family="donchian_trend", subject="donchian_trend@v1+adx_min")
# v.result: "pass" | "fail" | "continue" (a sequential test that needs more trades); v.why, v.p, v.effect_r, v.effect_sd, v.lo, v.hi
```

The gates, by tier:
- `screen.backfill`, `screen.job`, `screen.evolver`, `screen.invert`, `screen.invert_formation`
- `decide.climb_base`, `decide.climb_better` (by the swing score since T-120; `decide.climb_better_total` = the old rule, used under `objective: total`), `decide.climb_invented` (an invented filter, T-144: the same rule at 1.5 se), `decide.climb_neighbours`, `decide.climb_check` (the evolver's climb, T-69), `decide.climb_noise` (its noise test, T-82), `decide.switch_better` (the better-version switch, research/candidates.py, T-120), `decide.book_marginal` (the Book's marginal test, research/book.py, direction 11 part 3), `decide.formation`, `decide.verdict` (the analyzer's FAV / AVOID); `screen.evolver`, `decide.evolver_finding` and `decide.evolver_oos` belonged to the old search (replaced 2026-10-09) and stay only for the ledger's history
- `commit.promote`, `commit.retire`, `commit.holdout`, `commit.live`

A gate is an ordered list of **steps**, and every step is a method with its parameters. A gate passes when every step passes. It fails at the first step that fails, and the reason goes to the ledger.

```yaml
# control/evidence.yaml (sketch)
defaults:
  decide: {conf: {value: 0.90, min: 0.85, max: 0.95, auto: true}}     # min / max are the owner's
gates:
  decide.evolver_finding:
    tier: decide
    steps:
      - {method: floor, n: 100}
      - {method: paired, min_effect_r: 0.05}
      - {method: bh, q: {value: 0.10, min: 0.05, max: 0.20, auto: true}}   # later: online_fdr
  commit.promote:
    tier: commit
    steps:
      - {method: floor, n: 100}
      - {method: sequential, conf: 0.90, vs: champion}
```

**Who may change what:**
- **`min` / `max` are the owner's.** They mark the loosest and strictest a value may ever be.
- **`value`:** the Executor may set it inside the bounds (a commit, like `control/evolution.yaml`), and the calibrator moves it when `auto: true` (§6).
- **`auto: false`:** freezes a value.

## 4. Methods: the toolbox

Each method is a function registered by name (`src/tradelab/evidence/methods/`), with one contract: it takes the sample (values with their exit days, and a base to compare with) and its parameters, and returns pass, fail or continue, with its numbers. All of them are built; `cuped` is the one still planned.

- `floor`: at least n trades.
- `ci`: the day-clustered t interval of E is above 0, or below 0 for AVOID.
- `paired`: variant minus parent over the same days, with a day-clustered covariance and a one-sided p.
- `bh`: Benjamini–Hochberg over every test in the ledger for that family (Benjamini & Hochberg 1995).
- `neighbours`: a tuned value's ±1 step neighbours are positive too.
- `mean`, `effect`, `ratio`, `oos`, `drawdown`, `bootstrap_better`: the plain checks (does it pay at all, a big enough effect, enough of the parent's trades, the out-of-sample thresholds, the drawdown limit, the old bootstrap).
- `any`: passes when one of its sub-steps passes (retire = E clearly below 0, or the drawdown limit).
- `folds`: k of n walk-forward folds pass out of sample, with an embargo gap at each fold boundary so an open position can't leak (López de Prado 2018). Used by `decide.evolver_oos` since T-15 (3 folds, a 5-day embargo).
- `climb_better` (T-69, owner 2026-10-09; the biggest total R the goal, owner 2026-10-11; since T-120 only behind `decide.climb_better_total`, under `objective: total`): a variant is better than the climb's current best on the same train dates: total R higher, R a trade not lower, any number of trades, the paired gain of total R (each day's R difference, summed) ≥ `z` (1) day-clustered standard errors, better or equal in ≥ `year_share` (60%) of the years with trades. No FDR step: every step is judged against the one before on the same days, check (three unseen years) picks, and the backfill, placebo, stress and switch rule come after; every variant tried still counts in the ledger.
- `climb_check`: on the check window, total R and R a trade at least the base's (with `floor` 100 trades); under `objective: score` (T-120) the score at least the base's and a total above 0.
- `climb_score` (T-120, owner 2026-10-12, I-024; behind `decide.climb_better`): the swing score (docs/EVOLUTION.md §4.2). Both versions' daily R over the window's weekdays (zero days included), each scaled to a daily sd of 1; the day-by-day difference's mean ≥ `z` (1.0) standard errors, ≥ 0 in ≥ `year_share` (60%) of the years; the floors: ≥ `n` (100) trades, total > 0, R a trade after costs ≥ `cost_multiple` (1.0) × the round-trip `cost_r` (the cost guard). R a trade is no longer a condition: the cost guard does its job. Bounds (the owner's): z 1.0–2.0, year_share 0.60–0.80, cost_multiple 1.0–3.0. Behind `decide.climb_invented` (T-144, an invented filter: more freedom, a stricter bar) the same method at z 1.5 (bounds 1.5–2.5).
- `switch_score` (T-120; behind `decide.switch_better`, CLAUDE.md task F): from the versions' backfill cells (their trade logs and days, all tracks of a period together): the floors in each of 3Y, 5Y and 10Y, a score in 3Y and 5Y not lower than the old one's by more than `tol` (0.05, owner 2026-10-25: a safe gate that changes nothing recent may switch; they sit inside 10Y), on 10Y a paired gain ≥ `z` (1.3, about 90% one-sided) standard errors. Placebo, stress and the owner's hand pins stay outside the gate, as before. Bounds: z 1.0–2.0, cost_multiple 1.0–3.0, tol 0.0–0.10.
- `book_marginal` (PLAN.md direction 11 part 3; behind `decide.book_marginal`, research/book.py): ctx `book` (the members' daily R without the subject) and `candidate` (its daily R), `n` (its trades): every member scaled to a daily sd of 1, the book with it against the book without it, both at equal swing (`evolver/score.paired`), the paired daily gain ≥ `z` (1.3) standard errors with a mean above 0, on ≥ `n` (100) trades. `q` (0.10) is not a step: book.py applies Benjamini-Hochberg at q over every member tested in the same report (one-sided p of z) and shows it as a column. Information only, no ledger record. Bounds: z 1.0–2.0, n 100–1000, q 0.05–0.20.
- `climb_noise` (T-82, tools audit A-27 part 3, owner-approved I-020): the chain's gain (the pick's train total minus the base's, per base trade) against the same climb's gain on `paths` (100) shuffled price paths (docs/EVOLUTION.md §4 step 6): p = (1 + nulls at least as good) / (paths + 1) ≤ `alpha` (0.02, the owner's: bounds 0.01-0.02), every path run; it fails as soon as two nulls reach the gain. A Monte Carlo permutation p-value (Phipson & Smyth 2010: the +1 keeps it valid); the search-on-noise idea is falsify-quant/falsify's (AGPL: method only).
- **Meta-label jobs** (T-79, docs/RESEARCH.md → Research jobs): a model that skips trades is judged only out of sample (6 purged, embargoed time groups, every trade judged once; 5 CPCV paths) and helps only when the trades it skips clear `decide.verdict_avoid` (100 trades, a 90% interval wholly below 0), on most paths, and the trades it keeps pass `screen.job`; its `+meta` variant counts for the FDR. No new gate and no new number.
- `halving`: successive halving across windows, keeping the best 1/η at each rung (Jamieson & Talwalkar 2016; Hyperband, Li et al. 2018).
- `online_fdr`: LORD++ or SAFFRON. Each family has an alpha-wealth that every test spends and every discovery earns back, so a productive research line gets more room by itself and a barren one less, with the FDR still controlled over time (Foster & Stine 2008; Javanmard & Montanari 2018; Ramdas et al. 2018). This replaces `bh` in tier 2.
- `sequential`: an always-valid confidence sequence (the asymptotic one of Waudby-Smith et al. 2021) on E, or on the difference to a base, clustered by day. It holds at every daily look, so it can be checked every day and stops as soon as the answer is clear. A fixed 90% interval checked every day is wrong several times more often than 10% (the test shows it). It replaces the bootstrap for promote and the fixed interval for retire (mSPRT, Johari et al. 2017; confidence sequences, Howard et al. 2021).
- `dsr`: the Deflated Sharpe Ratio, which corrects the Sharpe for the number of trials in the ledger, for skew and for fat tails (Bailey & López de Prado 2014).
- **Against luck, over the whole library** (2026-10-15, `research/luck.py`; information, not a gate): once a day the Lab asks of each trading version and candidate, on 5Y and 10Y, whether the best of every version we ever backfilled would reach it by luck. The DSR of its per-trade R at both ends of the trial-count band (N = every family, one idea each · every try: every version, archive included, + the ledger's evolver trials + the jobs' variants; each try judged against its own noise, 1 / (trades − 1)), and White's Reality Check, studentised and recentred as Hansen's SPA (a clearly losing version keeps its loss, so the library's many losers don't raise the bar), with Romano & Wolf's stepdown p per version (Hsu, Hsu & Kuan's stepwise SPA): every backfilled version's daily R, one stationary bootstrap (mean block √days) shared by all, so the tries' correlation needs no count. `beats luck` = the DSR bar of `commit.holdout` at both N and the library p ≤ 0.05; `luck can explain it` = neither. results/data/luck.csv, shown in results/COMPARE.md → Against luck; `tradelab research luck`. A research job's sweep variants (and a filter's `+`) on 5Y or 10Y keep their daily R (research/jobs.py → data/research/jobs/daily/, 2026-10-16), so they are columns of the library and family bootstraps too: a version kept from a sweep is judged against the best of the values it was picked from (luck.csv `sweeps`); variants answered before then count in N only. The bootstrap sums each draw's runs from prefix sums (√days runs, not days rows), so thousands of columns stay cheap.
- `pbo`: the Probability of Backtest Overfitting, by combinatorially symmetric cross-validation over the family's variants (Bailey, Borwein, López de Prado & Zhu 2017).
- `flip`: the opposite trade's expected R after paying the costs twice, from an earlier `ci` step's top and the caller's costs per trade (`screen.invert`).
- `cuped`: variance reduction. Each trade's R is adjusted by what was known at entry (volatility, regime), which cuts noise by 20–50% without changing the rules (Deng et al. 2013). Later, and optional per gate.

**Adding a method:**
1. Write a function in `evidence/methods/<name>.py` and register it (`@method("<name>")`).
2. Write its tests: a planted effect passes, noise fails, and the error rate at its level is checked on simulated data.
3. Use it as a step in a gate's YAML.

No other code changes.

## 5. The ledger

`data/evidence/ledger.jsonl` records every test ever run, one line each:
- the gate and the method
- the family and the subject
- the data window and the cost model
- n, p, the effect (in R and in SD units), the interval, the parameters used, the result, and the time

It is the trial count for `bh`, `online_fdr` and `dsr`, and the calibrator's input. T-16 imports the evolver's `registry.jsonl` and the Formationer's `tests.jsonl` into it once; afterwards they write through the ledger.

**Counted ahead:** the discovery scan counts each candidate before any test (p = 1, `ahead: true`). When the Formationer tests that candidate's file, the test is the same hypothesis: the trial counted ahead gives way to it (`Ledger.pool`), so the candidate counts once; `Ledger.pool_all` still shows both.

**Forward outcomes:** when a version that passed tier 2 has been judged on the demo by `commit.promote` or `commit.retire`, its tier-2 entry gets `forward: good | bad`. That is the truth the calibrator learns from.

## 6. Self-tuning: the calibrator

`tradelab.evidence.calibrate` runs weekly in the research worker. It moves only values marked `auto: true`, only inside `[min, max]`, one step at a time, and logs every move.

- **Tier 2 (the evolver's FDR level α; any tier-2 `alpha` / `q` / `conf` marked `auto`):** it measures the **realised false-discovery rate**: of the versions tier 2 sent to the demo that have a forward outcome, the share that turned out bad.
  - The move needs at least 10 forward outcomes since the value's last move, and at most one step per value per month.
  - If the 90% upper bound of the realised rate is below the target (0.20), it loosens one step (for example q 0.10 → 0.12): we are too careful and research is slower than it needs to be.
  - If the 90% lower bound is above the target, it tightens one step: too many false wins reach the demo.
  - Otherwise it leaves the value alone.
- **Tier 1 (screen level, η):** it measures the **yield**, the share of screen survivors that pass tier 2.
  - Below 10%, the screen tightens: it wastes compute on noise.
  - Above 50%, the screen loosens: it is probably dropping good candidates.
- **Sample sizes:** the trades needed to see an effect of a given size in SD units come from each family's measured SD, so they update themselves as data grows. They're reported, not used as gates.
- **Honesty:** the calibrator reads only forward demo outcomes (new data). It never reads the holdout or re-reads history, so the tuning can't fit the past. Tier 3 is never tuned.
- **Visible:** each move is an event (`data/evidence/events.jsonl`). It becomes the BRIEF's `EVIDENCE` line and a table in SUMMARY.md. The Executor can revert a move or freeze a value (`auto: false`).

**What to expect:** the demo produces few forward outcomes (a handful a month at first), so the calibrator moves rarely and slowly. That's by design: a threshold should change only on real evidence.

## 7. Extending it

- **A new decision:** give it a gate name in the code, and a block in `control/evidence.yaml` with its tier and steps.
- **A new method:** see §4.
- **A new tier default or target:** edit `defaults` or `calibrate:` in the YAML. The bounds are the owner's.
- **A new source of truth for the calibrator:** later, real-money results, weighted above the demo. Add it to the forward outcomes (§5).

## 8. Where it lives

- **Code:** `src/tradelab/evidence/`: `config.py` (the YAML, the bounds, tuned values), `gates.py` (`Sample`, `Verdict`, `gate()`), `methods/`, `ledger.py`, `stats.py`, `calibrate.py` (weekly in the research worker's rotation), `exam.py` (`tradelab research holdout family@vN --yes` runs it after the holdout cells).
- **Callers:** the evolver (`search.py`: parent, screen, findings, neighbours, OOS; `lifecycle.py`: promote, retire, forward outcomes), the Formationer (`formations/run.py`), the analyzer (verdicts, the retire flag, segment findings, the BRIEF `EVIDENCE` line and SUMMARY's `EVIDENCE` section), the backfill's 5Y/10Y order (`screen.backfill`: promising tracks first, the rest in free time), research jobs (`screen ✓`, `screen.job`).
- **Data:** `data/evidence/ledger.jsonl` (trials, decisions, forward outcomes), `tuned.json` (the calibrator's values), `events.jsonl` (its moves), `calibrate.json` (its last run).
- **Next:** `cuped`; real-money results as a forward outcome source.


## 9. The archive rule for families (owner, 2026-10-06)

`tradelab archive suggest` (src/tradelab/archive.py) judges each version of a family on two questions, from
results/BACKFILL.md, never counting the same years twice (the periods are nested: 10Y holds 5Y holds 3Y):

| Now (3Y; 5Y when 3Y has under `min_trades`; never 1Y) | Overall (10Y total) | Decision |
|---|---|---|
| 90% interval wholly below 0 | anything | archive: it loses today, with proof |
| at most `working_r` a trade | not above 0 | archive: no edge now, none overall |
| at most `working_r` | above 0 | the Inventor: an edge that faded? |
| above `working_r` | not above 0 | the Inventor: a new regime, or luck? |
| above `working_r` | above 0 | keep |

A period counts from `min_trades`; until both are in, the family waits (10Y finished under `min_trades`: the
Inventor, it can't conclude). A family goes only when every version says archive. One sent to the Inventor is
archived after `inventor_days` unless it gets a new version or `# iterating` on its control/portfolio.yaml line
(research/archive_watch.json keeps the day it was sent). A family trading on the demo is never archived by the
rule: it is listed for the owner. Numbers: control/evidence.yaml → `archive` (`min_trades` 100, `working_r`
+0.02R, `inventor_days` 7; the bounds are the owner's). `working_r`: an edge under +0.02R a trade is eaten by a
small cost misjudgement (audit A-25). Archived files keep their tests in the ledger; `tradelab archive restore`
brings one back.

## 10. The small-sample route and the waiting list (owner, 2026-10-18)

"Many strategies are profitable but have few trades; if they are profitable, we should trade them." A version with
`small_sample.min_trades` (30) to `archive.min_trades` (100) trades on 10Y may trade on the demo when 3Y, 5Y and 10Y
are each above 0 **and its win rate beats its own break-even win rate**: P(at least its wins | its trades, a coin
weighted to the break-even rate) ≤ 1 − `conf` (0.90), one-sided binomial (research/waiting.py `judge`). The break-even
win rate is average loss ÷ (average win + average loss) of the 10Y trades after costs (analyzer/stats.py
`breakeven_wr`, the `be_wr` and `wins` columns of results/data/backtests.csv): a win rate means nothing without the
payoff (70% wins with 1R targets and 3R stops loses). With 1:1 wins and losses it asks 20 wins of 30, 25 of 40, 31 of
50, 36 of 60, 47 of 80. Then the same placebo and 3× stress jobs as any candidate (research/candidates.py), and it
trades at `size` (0.25) of the normal risk (`size:` on its control/portfolio.yaml line; the Trader takes a share in
(0, 1] only, and the minimum lot up to a normal trade's cap) until its 10Y has 100 trades. It is a "small-sample
candidate", never "proven" (knowledge/README.md). Why this is still a test: we have tried hundreds of versions, so a
dozen look this good on 20–60 trades by luck; the win test, the placebo and the stress cut most of them, and the
quarter size caps what the rest can cost.

**The 3-day rule** (`tradelab waiting`): strategies and formations move, they never hang. Each is trading, testing
(in the Lab's hands) or archived; whatever else waits for us is listed with its state (strategies: backfill,
widened, profitable, small_pass, small, few_losing, judged; formations: f_testing, f_widened, f_strategy,
f_confirmed, f_more_data, f_rejected), its next action and its last action (the newer of a commit to
strategies/<family>/ or the formation's file and its line in research/waiting.yaml). Outside the Lab's hands each
needs an action within `check_days` (3, **a hard limit**: research/waiting.py `HARD_DAYS`, no setting lengthens it;
the list is sorted by the longest without an action, `OVER` past the limit, `LAST DAY` at it), or `tradelab doctor` fails "The 3-day rule: strategies and formations move";
the Executor works them one by one (EXECUTOR.md → nothing hangs). The first answer for a profitable family short of trades is **more trades**: a
`<family>_wide` family, the same rule on more symbols or timeframes. Numbers: control/evidence.yaml → `small_sample`
(the bounds are the owner's).

## Sources

- Benjamini & Hochberg (1995), *Controlling the false discovery rate*, JRSS B.
- Foster & Stine (2008), *α-investing*, JRSS B. Javanmard & Montanari (2018), *Online rules for control of FDR*, Annals of Statistics. Ramdas, Zrnic, Wainwright & Jordan (2018), *SAFFRON*, ICML.
- Johari, Koomen, Pekelis & Walsh (2017), *Peeking at A/B tests*, KDD. Howard, Ramdas, McAuliffe & Sekhon (2021), *Time-uniform confidence sequences*, Annals of Statistics. Waudby-Smith, Arbour, Sinha, Kennedy & Ramdas (2021), *Time-uniform central limit theory and asymptotic confidence sequences* (arXiv 2103.06476).
- Ramdas, Yang, Wainwright & Jordan (2017), *Online control of the false discovery rate with decaying memory* (LORD++), NeurIPS.
- Bailey & López de Prado (2014), *The Deflated Sharpe Ratio*, Journal of Portfolio Management. Bailey, Borwein, López de Prado & Zhu (2017), *The Probability of Backtest Overfitting*, Journal of Computational Finance. López de Prado (2018), *Advances in Financial Machine Learning* (purged and embargoed cross-validation).
- Harvey, Liu & Zhu (2016), *…and the Cross-Section of Expected Returns*, Review of Financial Studies: why many trials need a stricter final bar.
- Jamieson & Talwalkar (2016), *Non-stochastic best arm identification*, AISTATS. Li et al. (2018), *Hyperband*, JMLR.
- Deng, Xu, Kohavi & Walker (2013), *CUPED*, WSDM.
