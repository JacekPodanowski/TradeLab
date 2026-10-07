# placebo-and-edge-or-luck-tests-in-practice
Searched: practitioner guides (Build Alpha, Gadelrab), GitHub validation repos (README + corpus findings read), Darwinex docs, 5 web searches. Result: 5 items. Blocked or empty sites: validatedstrategies.com (404 on every path incl. root — their placebo numbers survive only as a search snippet, marked unverified), web.archive.org copy of the same page (404).

## 1 · RULE · Matched random-entry / sign-permutation placebo, session- and symbol-matched
**Rules:** For one candidate strategy keep symbol, session window, calendar window, trade count, holding-period
distribution, risk per trade, exit rules and the cost model identical in both arms; randomise **only** the entry
timing (entries drawn inside the same allowed session bars of the same symbol). Repeat 1,000 times (≥200 minimum,
the number Validated Strategies uses). Pass = the real strategy's expectancy/Profit Factor sits **above the 95th
percentile** of that null distribution; Build Alpha's stricter bar is "≥10% better than the **best** random run",
never the average. Report the percentile, not just pass/fail.
**Source:** Yusuf Gadelrab, *Backtest Overfitting: How to Know Your Edge Is Fake*,
https://yusuf-gadelrab.github.io/guides/backtest-overfitting.html (opened); David Bergstrom, *Vs. Random Test*,
https://www.buildalpha.com/vs-random-test/ (opened); falsify corpus, https://github.com/falsify-quant/falsify
(README + corpus/FINDINGS.md opened).
**Evidence:** Gadelrab's own AVWAP-reclaim study (129 symbols, 10y, 4,933 trades): strategy +0.117R [95% CI
+0.057,+0.174], matched random entry +0.086R → **signal contribution +0.030R, CI crosses zero → not a validated
edge**. falsify: the Monte-Carlo permutation leg failed in **90% of 1,016** published-rule verdicts (83% near-fatal).
Validated Strategies (search snippet only, site 404s, unverified): cross-sectional G8 carry PF 0.844 with **33% of
sign-permutations beating it**; ETH/BTC cointegration trade beaten by 58%; Turtle breakout passed at the 99th
percentile; funding-rate harvest 0% of 500 shuffles.
**Critique:** an unmatched permutation pays different turnover than the real rule (shuffled signals trade more), so
the null can be dragged down by costs — either charge costs in both arms or in neither, and match the trade count
explicitly. Permutation is in-sample only: it says the signal did the work *in the data you have*, nothing about
persistence, so it must sit behind walk-forward, not in front of it.
**Survives costs?** It is a gate, not a trade; it must be run **after** costs, on net R, or it certifies a
pre-cost artefact. Costs.md's 4× round-trip rule still applies to the survivors.
**Next step:** add a `placebo_percentile` field to every TradeLab test report: matched random entry, 1,000 draws,
same session/symbol/hold, percentile of the real result. Anything under the 95th percentile is archived with the
failed list.

## 2 · RULE · Shuffled-path test of the whole parameter search (null search on structureless data)
**Rules:** Generate N = 100 synthetic price series that keep your market's drift and volatility but no exploitable
structure (`--null iid`), plus a **block** variant that preserves volatility clustering and short-horizon
autocorrelation (strictly harder — an edge that is only lag-1 autocorr passes iid and fails block). Run the
**identical parameter sweep** on each and take p = share of null searches whose best cell ≥ your real best cell;
pass at **p < 0.05**. Analytic cross-check (no simulation): noise ceiling `E[best of K] = SE(Sharpe)·√(2·ln K)`
with `SE ≈ 1/√years`, then deflate: `z = (observed − E[best]) / SE`.
**Source:** falsify README §5 (opened), https://github.com/falsify-quant/falsify; Build Alpha Vs. Random methods
01–03 (opened), https://www.buildalpha.com/vs-random-test/; Gadelrab noise-ceiling arithmetic (opened).
**Evidence:** falsify quotes its own output — "*Running this exact search on 100 structureless histories produced a
result this good 50% of the time*" = indistinguishable from noise; Build Alpha: real strategies must beat the
**best** random-strategy result under matched constraints (time window, EOD flatten, leverage), automated as a
pass/fail filter at "≥10% better than the best Vs-Random result". Arithmetic from Gadelrab: on 5 years of data the
expected best of 200 worthless variants is **Sharpe 1.46** (of 1,000 → 1.66); observed 2.00 after deflation →
effective **0.54**, confidence 89% (naive reading: p ≈ 1 in 250,000). False Strategy Theorem in the JRSS-significance
review: **three independent trials are enough** to push a Sharpe-1 result below 95% confidence.
**Critique:** the null search must run the *same* grid, the same fitness metric and the same window — a null built
from a different grid measures nothing. The synthetic series' drift choice biases it (a bull-drift null flatters
long-only rules). Counting K honestly is the hard part: K = configurations × re-runs × assets, not ideas.
**Survives costs?** Not a trade; but run the null search **with** the same cost model, or the real arm is charged
costs and the null is not.
**Next step:** for every strategy test, log `n_configs` actually evaluated (grid × symbol × timeframe × reruns) and
print the noise-ceiling Sharpe next to the observed one; a strategy whose observed Sharpe < noise ceiling is
rejected without further work.

## 3 · RULE · Darwinex-style percentile rank against 10,000 random strategies at equal risk
**Rules:** Normalise every candidate to a common risk target (Darwinex: max 6.5% monthly VaR; for us: fixed R risk
per trade), then compare its risk-adjusted return against the returns of **10,000 random strategies carrying the
same risk**, and rank it on a **percentile from 1% to 99%** (score 0–10 over the last 12 periods of experience,
Darwinex uses D-Periods). Pair it with the timing-robustness check: re-run the same trade list opening and closing
**10–50% earlier and later** (10 simulations per side) — an edge destroyed by a 10% timing shift is not a signal.
**Source:** Darwinex help, *What does the Performance (Pf) Attribute tell about a trading strategy*,
https://help.darwinex.com/performance-attribute (opened); Os/Cs attribute docs surfaced in the same search.
**Evidence:** Published vendor procedure: 10,000 same-risk random return streams, percentile 1–99, score 0–10,
explicitly sold as the way to "*identify the statistical illusions inherent in many trading strategies … long track
record, significant number of trades, seductive equity curve*" whose returns come from "*a small number of
excessively leveraged trades*". Os/Cs: 10 simulated trades per side at ±10/20/30/40/50%, original compared to their
average. No failure-rate statistics published by Darwinex.
**Critique:** proprietary and unauditable — we cannot reproduce their random-strategy generator or their risk
target, and a percentile against *their* population is not a percentile against ours. Their score also uses only
the last 12 periods, so it is short-window by construction.
**Survives costs?** Unknown — Darwinex does not state whether the 10,000 random streams are charged costs. Our
version must charge the same costs.md round trip to real and random arms alike.
**Next step:** cheapest faithful version = build the ensemble ourselves: same symbol, same session window, same
hold distribution, random direction + random timing, 10,000 draws, report percentile — this is item 1's null with a
percentile report instead of a 95th-percentile cutoff. Add the ±10–50% timing-shift A/B to every strategy test.

## 4 · RULE · Break-even cost in basis points = gross PnL ÷ total turnover (and the cost ladder)
**Rules:** Because net return is linear in the cost rate, the break-even cost is **exact, not searched**:
`breakeven_cost_bps = gross_PnL / total_turnover`. Pass = the break-even cost is at least **3–4× the cost we
actually pay** (costs.md's own "edge < 4× round trip rarely survives"). Then rerun the whole verdict at a cost
ladder (1×, 2×, 4×, 8× what we pay) and report the multiple at which the verdict flips — "survives up to X, we pay
Y" is the reportable number, not "SURVIVED".
**Source:** falsify README §2 and `--cost-cliff` (opened), https://github.com/falsify-quant/falsify; cost-stress bar
"breakeven multiple ≥ 1" in https://github.com/TenseUp/overfit-gauntlet (README opened).
**Evidence:** falsify worked example: "*Dead on costs. The edge is 4.1 bps per unit of turnover and trading costs
5.0 bps — you are paying 1.2× your edge to collect it.*" Its `--cost-cliff` ladder printed 93.0 at 0.85bp → 82.6 at
5bp → 58.0 at 10bp → 1.7 at 25bp, "survives up to 9.4 bps per turnover; this spec charges 0.85 (11.0× headroom)".
Corpus failure rates (1,016 verdicts, 18 published rules at their source's own parameters): **51% could not clear
their own trading costs** at preset rates (45% near-fatal), before any overfitting question; repricing the same
bytes to retail rates (equity 0.85→25.5bp, crypto 6.5→60.5bp) took the median score 3.8 → 0.7, SURVIVED 28 → 4 and
destroyed **77% of the PLAUSIBLE+ cells**. Winner's survival tracked turnover, not the rule.
**Critique:** the corpus is daily crypto/equity — our intraday book turns over far faster, so the 51% understates
our exposure; bps per unit of turnover must be converted with the actual price level of each symbol (costs.md is in
price units). Same-bar/one-sided cost bugs make the break-even number meaningless (see researcher.md audit list).
**Survives costs?** This *is* the cost test; it should run before any placebo, because it kills more candidates
(51%) than any other single leg.
**Next step:** print `breakeven_cost` and `cost_headroom = breakeven / actual` for every strategy and formation on
our seven symbols; archive anything with headroom < 4×.

## 5 · RULE · One acceptance battery with published pass bars (DSR, PBO, placebo, OOS, plateau, sample)
**Rules:** A promotion gate where **every** bar must pass: PSR > 0.95; DSR > 0.95 at the disclosed `n_trials`;
sign-permutation p < 0.05; bootstrap-vs-zero p < 0.05; block-bootstrap Sharpe CI lower bound > 0; mean OOS Sharpe
> 0.5; PBO < 0.3 = PASS and < 0.5 = WARN (PBO ≈ 0.5 means the in-sample winner is chosen wrongly in half of all
train/test splits); parameter plateau = mean of the 8 neighbouring grid cells ÷ peak ≥ **0.6**; ≥**100** out-of-
sample trades per free parameter (30–100 = suggestive, <30 = discard); cost-stress breakeven multiple ≥ 1.
**Source:** Dominic Falso, *overfit-gauntlet*, https://github.com/TenseUp/overfit-gauntlet (MIT, README opened);
Aliipou/backtest-audit PBO verdict thresholds (already in known.md, `PASS if pbo < 0.3, WARN if < 0.5`); Gadelrab
plateau/trades-per-parameter rules (opened).
**Evidence:** falsify corpus kill rates per leg across 1,016 verdicts: Monte-Carlo permutation 90% failed / 83%
near-fatal, Deflated Sharpe 77% failed, cost breakeven 51%, PBO 52%, regime concentration 50%, causality 0%;
median score **3.8/100**, only **8% reached PLAUSIBLE or better**, 80% "NO EDGE FOUND". Search premium: median
**+0.27 Sharpe** free for reporting the best grid cell instead of the published one (75th pct 0.50, max 2.37); 24%
of cells had a best-in-grid ≥0.5 Sharpe above the source's own version. Window choice alone: median 11.5 full
history vs 3.7 recent window, 13 of 19 PLAUSIBLE+ cells failed on the shorter window.
**Critique:** DSR only corrects for the trials you *declare* — falsify's answer is that the tool must run the grid
itself so the count cannot be understated; also the DSR variance footgun (passing `var=0` silently downgrades DSR to
plain PSR). PBO needs the whole matrix of variant returns, not one equity curve. Plateau ratio rejects a genuine
real edge only if the grid is too coarse; use 2-D slices through the chosen point.
**Survives costs?** Yes by construction — cost stress and the break-even bar (item 4) are members of this battery,
and cost is where 51% of published rules already die.
**Next step:** adopt the bar list verbatim as TradeLab's promotion gate and put each bar's number in the test
report; count `n_trials` per test run and freeze it before looking at results.

## Good places for future searches
- https://github.com/falsify-quant/falsify: full seven-leg battery + `corpus/FINDINGS.md` (1,016 verdicts, per-leg kill rates). **AGPL-3.0** — describe the method, do not copy code.
- https://github.com/TenseUp/overfit-gauntlet: MIT, exact pass bars (PSR/DSR 0.95, p<0.05, OOS Sharpe>0.5) plus a static lookahead linter (LA01–LA08) worth reusing on our backtest code.
- https://github.com/raphael2025/deflate · https://github.com/OutOfSampleLab/oos-lab · https://github.com/abhinay/skepsis · https://github.com/Neyt/How-To-Backtest-Correctly: DSR/PBO/CSCV/haircut implementations, MIT/Apache — from search results, READMEs not opened.
- https://github.com/matt-tokarz/strategy-edge-audit: five-tier cost stress (10+2 → 30+10 bps RT) and REAL/FRAGILE/THIN/OVERFIT verdicts — search result only, not opened.
- https://www.buildalpha.com/vs-random-test/ and the rest of its Robustness Testing Guide: three random-baseline constructions, 10%-over-best-random filter.
- https://yusuf-gadelrab.github.io/guides/backtest-overfitting.html: the arithmetic (noise ceiling, plateau, trades-per-parameter, matched random entry) with worked numbers.
- https://help.darwinex.com/performance-attribute: 10,000-random-strategy percentile and the Os/Cs timing-shift idea.
- https://validatedstrategies.com: **404 on every path** (root, /strategy/ORB, /research/the-placebo-test) — their pre-registered 11-gate battery with a random-permutation placebo is only a search snippet; do not spend budget here.
