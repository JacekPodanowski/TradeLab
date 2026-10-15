# levels-close-confirmed-break-and-flip-evidence

Searched: arXiv (Chung & Bellotti), QuantParadox (3 articles + sitemap), Turnmarks, Interactive Brokers campus, TradingView script listings, GitHub repo search. Result: 5 items. Blocked or empty sites: SSRN, ScienceDirect, quantifiedstrategies (blocked); GitHub repo search for support/resistance flip backtests returned nothing.

## 1 · RULE · A break is a close through the level, not a wick; measure it in ATR with a random-line placebo
**Rules:** Define a level mechanically (a swing high or low, confirmed only after N bars have closed beyond it; walk the history forward so the active-level list at bar t holds only what was derivable then). Give every level a death/expiry rule or the chart fills with levels. Define interaction as price coming within some multiple of ATR of the level (the width is a param, fixed once, never re-widened). Grade each interaction three ways — rejected, broken, or neither within a fixed horizon — and compare against the same measurement on levels drawn at random prices in the same range. A "break" is a close through the level; a wick through it is not a break.
**Source:** QuantParadox, "Do Support and Resistance Levels Actually Work?", https://www.quantparadox.com/blog/support-resistance-backtesting
**Evidence:** Methodology article, no numbers: no sample sizes, markets, periods or costs. Its stated null is levels at random prices in the same range; if a random line rejects about as often as a swing level, the structure adds nothing. It reports the platform grades out-of-sample by default and that "freshness" mattered more than touch count in their testing. Not a quantitative result.
**Critique:** Vendor blog selling a backtesting platform; every quantitative claim is withheld. The ATR-zone width is an admitted free parameter, and testing several widths and reporting the best is a search. The three-way grade is the honest part (a two-way grade that drops inconclusive cases flatters itself).
**Survives costs?** N/A — it is a definition, not a trade. Its value is that it is the exact test harness a level edge must pass before costs.
**Next step:** Adopt this as the break/touch definition and the random-line placebo in any TradeLab level test; do not accept a level rule that was graded only in-sample.

## 2 · FORMATION · Close-confirmed break, then the first retest from the far side holds (bounded age)
**Rules:** Three ordered events. (1) Level formation: a support or resistance level exists. (2) A genuine break: price *closes* beyond the level by a fraction of ATR (a wick through is not a break — the level has not changed roles). (3) A later approach from the far side within a stated window, which is touched but not closed through; that bar completes the pattern and the trade is taken in the break's direction. Both failure modes the source names are encoded: a break that was never real, and a retest that arrives too late. Symbols/timeframes: not stated by the source — the draft uses liquid CFDs (EURUSD, GBPUSD, XAUUSD, NAS100, US500, BTCUSD) at M15/H1, 24h; thresholds are params (close buffer 0.25 ATR, zone 0.5 ATR, max 20 bars).
**Source:** QuantParadox, "Support Turned Resistance: Does the Flip Actually Hold?", https://www.quantparadox.com/blog/flip-zone-trading
**Evidence:** The source says flip behaviour is "one of the structural patterns that held up in our own out-of-sample testing rather than dissolving under it", and that each of the three events is mechanical and gradeable. It states a null was used (arbitrary price levels) and that most other structural patterns came back "between weak and worthless". It publishes **no** sample sizes, markets, periods, ATR multiples, hit rates, costs, or out-of-sample numbers. Not replicated anywhere found.
**Critique:** No numbers at all, so "held up out-of-sample" cannot be checked. This revisits lines we have already run down: formation `breakout_retest_pd_level` (in use) and `d1_level_break_h4` (in use); formation `pivot_boundary_breakout` failed (3Y -0.030R/tr on 1697, 10Y -0.12R/tr on 5678); the canned-index retest `nas100_orb_retrace` lost and was no better than its random-direction placebo. The difference here is only the close+ATR-fraction break and the max-age cap, which the source says are the two things that make it work. The ATR zone and max age are params and can be searched into existence.
**Survives costs?** Unknown and at risk: a 1-ATR target on M15/H1 CFDs sits near the ~4x round-trip line in costs.md, and every prior level-retest line we have after costs is negative. It must clear costs after the placebo, not gross.
**Next step:** Run the draft; force the age cap and the close buffer, and grade it against random levels at the same ATR distance before believing any positive.
**File:** formations/flip_retest_close_break.yaml

## 3 · RULE · Level strength is freshness/age, not touch count — and as a standalone that is already dead for us
**Rules:** Do not treat "the level held three times" as evidence; bucket approaches by prior touch count while holding elapsed time constant, because an old level with five touches differs from a fresh one in two ways at once. Use level age (and what happened to it since formation) rather than a touch count.
**Source:** QuantParadox, "Do Support and Resistance Levels Actually Work?", https://www.quantparadox.com/blog/support-resistance-backtesting ; and Chung & Bellotti, "Evidence and behaviour of support and resistance levels in financial time series", https://arxiv.org/html/2101.07410
**Evidence:** QuantParadox: "the more consistent pattern was about freshness rather than touch count", presented as a working finding, with no numbers. Chung & Bellotti measured the decay directly: bounce probability rises with prior bounce count but decays with time since the level formed; reported edge windows were about 350 minutes for a level with one prior bounce on EURUSD and about 900 minutes for four bounces, under 300 minutes for a one-bounce BRENT level; EURUSD 372,607 minute entries, BRENT 307,678, LLOY 127,606; they used a permutation placebo of 1,000 shuffled-return series. Our own tests already rejected both halves: `sr_level_age_decay` (264,519 events, excess +0.01R, -0.31R per trade after costs on 344,510) and `sr_touch_count_bounce` (1,806,159 events, excess -0.00R, inverse failed too); the "levels-touch-count-and-age-effect" lead is already reviewed and dropped.
**Critique:** QuantParadox gives no numbers; Chung & Bellotti define a break with a price-increment band, not a close beyond by ATR, and their windows are single-year 2018 samples, so their "expiry in N minutes" does not transfer directly to our bars. Bounce-count base rates also rise mechanically with more tests.
**Survives costs?** No as a standalone — our own age/decay trades are -0.31R after costs. Age is only worth using as a filter inside a break/flip test, never as the edge itself.
**Next step:** Do not re-open age/decay as a trade; only carry "fresh level" as a filter param inside item 2, and cite the decay windows as the prior for the max-age choices.

## 4 · NOT-TO-TRADE · A level is reached about as often as a mirrored line the same distance away
**Rules:** Not a strategy. The finding: the probability that price reaches a level is about the same as for a line placed the same ATR distance on the *other* side of price. So any level idea whose edge is "price gets to the level" is measuring the general drift/volatility of price, not the level.
**Source:** Turnmarks, "Levels", https://turnmarks.com/levels
**Evidence:** 2.2M observations across 17 instruments, hourly bars 2000-2026, train before 2024 and holdout after 2024 (216 cells; median error 0.6 pp, max 4.5 pp); distances expressed in ATR. Reported null: every level is reached about as often as a mirrored line the same distance on the other side. No per-instrument tables shown on the page.
**Critique:** Vendor landing page for a level tool; the null is stated without the underlying distributions, and "reached" is not "rejected at" — a real flip edge lives in the conditional next-move, not the reach probability. So this does not refute flip behaviour, it refutes reach-based level stories.
**Survives costs?** N/A. It is a reason to reject level rules that only claim reach.
**Next step:** Keep as the null any TradeLab level rule must beat; require the edge to be in what price does *after* touching, graded against a mirrored line.

## 5 · LEAD · Interactive Brokers webinar deck "Which support/resistance levels actually work"
**Rules:** Not given on the page. Claims backtests of seven indicators plus volume and gamma/delta positioning, in a webinar format.
**Source:** Interactive Brokers Campus, "Which support & resistance levels actually work", https://www.interactivebrokers.com/campus/webinars/which-support-resistance-levels-actually-work
**Evidence:** Landing page only; it offers a "Download Presentation Document". No sample sizes, rules, costs or outcomes are on the page.
**Critique:** A broker webinar; the deck may be vendor-flavoured and the numbers, if any, unverifiable without the deck.
**Survives costs?** Unknown, nothing quantifiable on the page.
**Next step:** Pull the presentation document; if it contains exact rules and numbers, bring it back as a STRATEGY/FORMATION.

## Good places for future searches
- https://www.quantparadox.com/blog/market-structure-break-trading : same research series, break-of-structure continuation (seen in the sitemap I opened, not read).
- https://www.quantparadox.com/blog/breaker-block-trading : breaker blocks, the flipped-zone idea under its SMC name (seen in the sitemap, not read).
- https://www.quantparadox.com/blog/backtest-liquidity-sweeps : how the series tests sweep-vs-break with a null (seen in the sitemap, not read).
- https://in.tradingview.com/scripts/backtest : a listing-page excerpt showed a placebo-controlled zone test — Risk unit ATR(14) at confirmation, barrier 2.0R, time limit 100 bars, 3 placebos per zone, BTCUSDT 49.5% / ES1! / EURUSD ~51.4%, 14 estimates within 1.49 SE of zero — but attribution between mixed scripts is unresolved, so verify the script before citing.
- https://turnmarks.com/levels : the reach/null dataset; ask whether the underlying distributions are published.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #2 `flip_retest_close_break` (formation): Imported: `formations/flip_retest_close_break.yaml`, untested; the Lab tests it by itself
