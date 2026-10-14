# fibonacci-retracement-reaction-vs-random
Searched: academic papers (ESWA via the UPV mirror, SSRN, PMC, a Macalester thesis), practitioner test sites (Ampeld, MPM Markets, Adam Grimes, forexop, paperswithbacktest), and GitHub repos with the test code. Result: 5 items. Blocked or empty sites: SSRN full text (Cloudflare 403); sciencedirect (paywall); GitHub search API (403 rate limit, shared IP).

## 1 · NOT-TO-TRADE · Fibonacci retracement levels: no reaction beyond a random level of the same swing
**Rules:** the claim under test — after a measured swing, price turns at the 38.2%, 50% or 61.8% retracement of that swing more often than at an arbitrary level drawn on the same swing.
**Source:** Tsinaslanidis, Guijarro & Voukelatos, "Automatic identification and evaluation of Fibonacci retracements", Expert Systems with Applications 187:115893 (2022), free full text https://riunet.upv.es/server/api/core/bitstreams/07add8c4-4239-44e7-bf1f-93d66108918d/content ; Ampeld, "Do Fibonacci Retracements Work? We Tested 22,400 Pullbacks" (2026) https://ampeld.com/learn/do-fibonacci-retracements-work ; Grimes, "Testing Fibonaccis (1/2)" (2013) https://www.adamhgrimes.com/testing-fibonaccis-12/
**Evidence:** Tsinaslanidis et al: 160 blue-chip stocks (Dow 30, DAX 30, NASDAQ 100), daily, Jan 1968 – Mar 2019 (>50y); logit of bounce-on-Fibonacci vs bounce-on-non-Fibonacci gives a slope whose bootstrapped 95% CI contains zero in all three markets (500 reps); widening the zone to ζ=6% makes non-Fibonacci zones bounce *more*; a Fibonacci trading rule fails to beat a matched random non-Fibonacci rule for every holding period j=0..20 days. Ampeld: 22,400 swings, 26 markets — 47.6% of 15,158 Fibonacci-level touches reversed, identical to 47.6% of 19,410 ordinary-level touches. Grimes: 600 stocks, 16 futures, 6 FX pairs plus random-walk/GARCH controls — no clustering of retracements at craft ratios (mean 63–65%, sd 21%). Batchelor & Ramyar (DJIA 1914–2002, 2000 bootstraps): no significant clustering.
**Critique:** a "bounce" is only ever counted at swing points the analyst already picked, so a level is never tested against a swing it did not help define; wider zones mechanically create more "bounces", which is why zone-width results look positive until the random benchmark is applied.
**Survives costs?** no — the gross effect is already indistinguishable from zero, so it cannot clear ~4× the round trip.
**Next step:** run the two drafts below; the null is strong, so treat any positive as data-mining unless it beats the engine's own random-level baseline.

## 2 · FORMATION · Fibonacci retracement of the prior swing and the reaction there
**Rules:** rolling swing = highest high / lowest low of the last $lookback bars; long when the close crosses back above level = high − $fib×(high−low) after trading below it; short when the close crosses back below level = low + $fib×(high−low) after trading above it; claim = price moves $move_atr×ATR(14) in the prior swing's direction within $horizon_bars. M15/H1/H4, 7 symbols; $fib is the level under test.
**Source:** same three sources as item 1 (this is the exact pattern they test).
**Evidence:** item 1 — the pattern is real and common, the reaction is not.
**Critique:** a rolling-window swing is a loose proxy for the "significant swing" a trader draws, and $fib is the whole question — the web evidence says 0.382/0.5/0.618 is not special.
**Survives costs?** expected no; the engine's own control is the test.
**Next step:** test the formation's excess against a placebo level; if it is true on too many bars, rebuild it on a confirmed swing (`structure`).
**File:** formations/fib_retracement_reaction.yaml

## 3 · STRATEGY · Fibonacci 61.8% pullback with a trend filter
**Rules:** long only, H1/H4, UTC; filter EMA($ema_fast) > EMA($ema_slow); enter at market when the close crosses back above the 61.8% retracement of the last $lookback bars; stop $sl_atr×ATR(14); target $tp_atr×ATR(14); time exit after $time_exit_bars; $fib/$lookback/$sl_atr/$tp_atr tunable.
**Source:** jmahana16/fibonacci-backtest-monte-carlo (github) https://github.com/jmahana16/fibonacci-backtest-monte-carlo ; MPM Markets / Barot, "Do Fibonacci Pullbacks Actually Make Money?" https://mpmmarkets.com/research/do-fibonacci-pullbacks-actually-make-money.pdf
**Evidence:** jmahana16: 238 trades, 10 US large-cap daily, 12y, expectancy −0.259R/trade, p=0.00016. MPM: gold/silver/NQ/ES daily, Apr 2019 – May 2026, costs modeled; pooled Fibonacci-exit R ≈ 0, and the best exit (hold N days at the 38.2% level) beat only 74.0% of matched random-level sets (a null needs 95%); a claimed gold 89.4% result did not replicate.
**Critique:** the source stops/targets are swing-relative; the engine only expresses fixed ATR brackets, so the draft is a faithful entry with an approximate bracket.
**Survives costs?** no — two independent tests put the entry edge at or below break-even before our spread, and it pays the spread once per trade on H1/H4.
**Next step:** confirm the loss on our data/costs; doubles as the positive control that the formation's detector works.
**File:** strategies/fib_retracement_pullback/v1.tsf.yaml

## 4 · RULE · Pullback-depth base rates and the fixed reward:risk at 61.8%
**Rules:** as facts — of measured swings, ~97% reach the 23.6% retracement, 88% the 38.2%, 79% the 50%, 70% the 61.8%, 58% the 78.6%, 48% a full retrace; mean retracement ≈ 63–65% (sd 21%).
**Source:** Ampeld (depth distribution); Grimes 2013 (mean retracement).
**Evidence:** 22,400 swings / 26 markets (Ampeld); 600 stocks, 16 futures, 6 FX (Grimes). Consequence: entering at the 61.8% retracement leaves the average swing only ~30% of its range to run, so a stop just beyond 61.8% is taken before the target roughly 70% of the time; a 61.8% entry with the stop at the swing origin has R:R = 61.8/38.2 = 1.618, a break-even win rate of 38.2% (jmahana16).
**Critique:** these base rates hold for Fibonacci and non-Fibonacci levels alike, so this is a sizing/expectancy fact, not an edge.
**Survives costs?** it is a cost input: a 61.8% limit entry needs >38.2% wins after costs, which the tests do not find.
**Next step:** use it as the break-even benchmark when judging items 2–3.

## 5 · LEAD · The dissenting positive results (cross-sectional / lower fidelity)
**Rules:** Shanaev & Gibson: long (short) S&P 500 stocks near Fibonacci support (resistance), weekly rebalance, plus a direct fit of index/FX series to the 0/38.1/50/61.2/100% levels. portakal3913: Nasdaq100/S&P500/gold/BIST100 daily, 2010–2026, enter at the deepest valid level of a 90-day swing, stop below the signal bar, target the 1.618 extension.
**Source:** Shanaev & Gibson, "Can Returns Breed Like Rabbits?", SSRN 4212430 (abstract + summary at https://paperswithbacktest.com/strategies/can-returns-breed-like-rabbits-econometric-tests-for-fibonacci-retracements ; full text blocked); portakal3913/fibonacci-retracement-deep-dive (github).
**Evidence:** Shanaev & Gibson report positive Fama-French alpha and market timing, but a faithful reimplementation on daily US stocks 1990–2026 returns −12.9%/yr, Sharpe −0.73, −99.7% max drawdown (paperswithbacktest.com) — the claimed alpha does not reproduce as a trade. Their "important" levels are estranged values (38.1%, 61.2%) and include the 0/100% swing ends any trend model fits. portakal3913 gets +1.4%/trade (p<0.000001) with the 78.6% level strongest, not 61.8% — the opposite of the classic claim — on daily bars with no cost model and an extension target.
**Critique:** both mix the level with a trend or cross-sectional model and never isolate the level against a random level; the portakal result omits costs and contradicts the level ordering it claims to support.
**Survives costs?** unproven: the one faithful reimplementation loses; the other models no costs.
**Next step:** to pursue, test the level cross-sectionally (rank stocks by distance to a Fibonacci level vs a matched random level) — our engine cannot express that, so first confirm a level-agnostic effect exists in the source data.

## Good places for future searches
- https://riunet.upv.es/server/api/core/bitstreams/07add8c4-4239-44e7-bf1f-93d66108918d/content: free full text of the ESWA Fibonacci-vs-random paper (new).
- https://ampeld.com/learn/do-fibonacci-retracements-work: 22,400-swing Fibonacci-vs-random study with depth base rates (new).
- https://mpmmarkets.com/research/do-fibonacci-pullbacks-actually-make-money.pdf: Fibonacci pullbacks against a random-level benchmark, with costs (new).
- https://www.adamhgrimes.com/testing-fibonaccis-12/: Fibonacci test with random-walk/GARCH controls (new).
- https://github.com/jmahana16/fibonacci-backtest-monte-carlo , https://github.com/MikeLuvsCake/ote-retracement-backtest , https://github.com/portakal3913/fibonacci-retracement-deep-dive: runnable Fibonacci test code with random/OTE baselines (new).
- https://www.forexop.com/fibonacci-retracement-myth-reality/: G10, 40,243 corrections vs other levels.
- SSRN (Cloudflare 403), sciencedirect (paywall), GitHub search API (403 rate limit) — not usable this run.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #2 `fib_retracement_reaction` (formation): Imported: `formations/fib_retracement_reaction.yaml`, untested; the Lab tests it by itself
- item #3 `fib_retracement_pullback` (strategy): Imported: `strategies/fib_retracement_pullback/v1.tsf.yaml`, untested; the Lab tests it by itself
