# The Nature of Money

*A scientific report on how the markets work. Its proof is the profit of the strategies built on it.*

Written and rewritten once a day by the Researcher (RESEARCHER.md). Every law below states its status (proven,
under test, contradicted, not testable yet) and cites its test: proven rules in [worked.md](worked.md), disproven
ones in [failed.md](failed.md), the ones waiting in [under_test.md](under_test.md). Every past market state is kept,
dated, in [history/](history/).

**First edition:** 2026-10-13. **This edition:** 2026-10-16, Researcher (Sonnet 5.5).

## Introduction

Markets are crowds that must trade, with money that is borrowed, benchmarked or scared. A price move is only the footprint of that crowd: what it believes (mood), what it must do (margin, stops, mandates) and what it costs to act (spread and slippage). Anything that works is one of these three seen from a profitable side. So the report is organised the same way: the mood, the behaviour it leaves in prices, and then the strategies that survived our tests, which are the proof. Our test is hard on purpose: ten years of our broker's M1 data, costs included, at least 100 trades, a random-direction placebo, and no claim from the last six months. Most of what the books say fails it (failed.md); the short list that passes is below.

## The market now

*Edition of 2026-10-16, Researcher (Sonnet 5.5). Today's news file was complete; the previous state is saved in history/2026-10-15.md.*

**The state in one line (my reading):** the shock was a targeted flush of the AI and chip complex, not a systemic break: hot CPI and PPI did not lift yields (the 10-year fell about 10-13bp to ~5.07% and the dollar slipped to ~102 from an 18-month high), US indices ended the day flat to up (S&P 500 7,744, +0.3%) while Asia bounced on Friday after the Nikkei's sixth straight fall (-4.9% on the 15th).

**Fear & Greed:** CNN's index is **32 (fear)**, 32 at the previous close, 40 a week ago, 28 a month ago, 27 a year ago. The crypto index is **63 (greed)** (53 yesterday, 62 the day before). Source: results/SENTIMENT.md, results/data/sentiment.csv.

**The crowd's attitude (my reading):** the index fell 18 points in two days (45, then 27 on the 14th) and then held at 32 while price recovered, so the mood is still ahead of the tape: stock strength (10), breadth (10) and options (23) stay in extreme fear, while junk-bond demand (51) and volatility (50) are neutral, down from greed. That is a crowd that hedged hard and is not chasing: hedges are paid for, stocks are not owned broadly, the market rose on rotation (equal-weight S&P +1.3%, defensives and healthcare) rather than on leaders. Crypto flipped back to greed on a bounce after about $0.95bn of long liquidations: the crypto crowd's mood is the faster and less anchored one.

**What drives it:** two forces that disagree. Inflation data are hot (PPI +1.3% m/m, the largest since 2022), which kept hike talk alive; but long yields fell because of a flight into Treasuries from AI-credit fears and Chinese custody shifts, so bonds and gold (about $4,170, near a record) behaved as havens while risk assets and the dollar softened: a stagflation-flavoured tape. Oil (WTI about $98) is bid by Hormuz and refinery attacks. The Fed's October-hike odds fell from about 50% to 25-34%.

**Our own evidence:** unchanged in kind: slow trend and breakout families lead the newest backfills (tokyo_fix_gotobi v4 10Y +0.07R a trade on 1,629; keltner_d1_trend v2 +0.12R on 539; pgo_breakout_f v1 +0.10R on 831, formation edge not yet clear); 27 more items archived, mostly crossover and pattern rules that earn today but lost over ten years (results/SINCE.md). The first mild-fear test answered against the law's null: mild fear did worse than random closes (below).

**What changed since the last edition:** the risk-off turned from a rate shock into a contained tech unwind; the index held at 32 instead of falling further. My reading, not a signal.

**The calendar ahead:** today US options expiry, Warsh speaks, Michigan sentiment, euro-area final CPI; 19 Oct Canada CPI and China Q3; 21 Oct UK CPI and NZ CPI; 23 Oct flash PMIs; FOMC 27-28 Oct, BoC 28 Oct, ECB 29 Oct, BoJ 29-30 Oct; BoE 5 Nov.

## General laws: the psychology of the mass

**K-mass-001 · A panic is forced selling, so it rebounds.** *Claim:* after a one-day fall of more than 2.5 daily ATR, price recovers within a week. *Why:* margin calls and stop-outs sell regardless of value; when they are done, the price has overshot. *Evidence:* papers (De Bondt & Thaler; Brunnermeier & Pedersen); ours: the one-day test has too few events (39 on 23 symbols' ten years, 59 widened: +0.12 ATR excess, interval across 0), and the wider version with a volatility spike was inconclusive (trend_crash_rebound_wide, +0.05R a trade). A panic day is rare, so the law may be true and untradable. *Status:* **under test, inconclusive** (formation herd_climax_reversal, K-mass-001 in under_test.md).

**K-mass-002 · Euphoria exhausts itself.** *Claim:* after seven rising days in a row, the next week gives back part of the run. *Why:* a long run means extrapolating, overconfident buyers. *Evidence:* models (Barberis-Shleifer-Vishny; Daniel-Hirshleifer-Subrahmanyam); ours: 162 events, excess -0.02R, interval top +0.09, -0.09R a trade after costs (formation herd_euphoria_streak, failed.md). *Status:* **contradicted.** A streak of gains does not predict a fall; the crowd keeps buying (the same lesson as the failed short-horizon reversals).

**K-mass-003 · Extreme fear marks a buying chance, extreme greed does not mark a selling chance.** *Claim:* after CNN's index closes under 25, the S&P 500 and Nasdaq rise more often over the next 4 weeks than on random days. *Why:* fear forces de-risking; greed is slow and can persist. *Evidence:* Brown & Cliff, Baker & Wurgler. Ours (the engine now reads the index): the US test had 38 events (too few); its widened form (342 events, 23 symbols) gave +0.17 ATR excess, interval [-0.03, +0.37], +0.08R a trade after costs on 1,024, still inconclusive. The crypto version had 82 events and went the other way (excess -0.34, hit 24% against 35%): in crypto, extreme fear did not mark a bottom. *Status:* **under test, leaning supported for stocks, contradicted for crypto so far.** The mirror is K-mass-004, now under test (formations crypto_extreme_greed_pullback, fear_index_extreme_greed_pullback).

**K-mass-004 · Extreme greed does not mark a selling chance.** *Claim:* after the index closes above 75, a short does no better than at random. *Why:* greed is slow, and momentum keeps buyers in. *Evidence:* ours: both versions answered with too few events (US stocks 20, crypto 42, widened 70: +0.12 ATR excess, interval [-0.29, +0.52]); no verdict. *Status:* **under test, too few events** (K-mass-004).

**K-mass-005 · Only extreme fear pays, not mild fear.** *Claim:* after CNN's index closes between 25 and 40, US stocks do no better over the next 4 weeks than on random days. *Why:* mild fear is the normal state of an ordinary correction; forced sellers appear only at the extreme. If mild fear pays as much as extreme fear (K-mass-003), the edge is just stocks' upward drift. *Evidence:* ours: 66 events (too few), the long reached its 2-ATR target in 24% of cases against 38% at random closes, excess -0.43 R, interval [-0.76, -0.10]. Mild fear was a worse time to buy than a random day, so the buying edge in K-mass-003 is not the drift of stocks. *Status:* **under test, leaning supported** (formation fear_index_mild_fear_control, archived as needs_more_data; K-mass-005). Today's reading, 32, is in this zone.

**K-mass-006 · A sudden collapse of the mood is forced de-risking and unwinds.** *Claim:* after the index falls 8 points or more in a day, US stocks reach a 2-ATR gain before a 1-ATR loss within 4 weeks more often than at random closes. *Why:* a one-day drop is hedges bought at once and positions cut by rules, not a slow change of view; when the forced part is done the price has no sellers left. It differs from K-mass-003 (a level) in testing the speed. *Evidence:* none yet; 14 October (45 to 27) is the case that suggested it, and the market recovered within two days. *Status:* **under test** (formation fear_index_sharp_drop_rebound, K-mass-006).

**Narrow leadership is fragile (observed, now confirmed once, not yet a law).** On 13-14 October breadth sat in extreme fear while junk-bond demand and momentum were in greed; the first rate shock (a hot CPI) resolved it downward, with the leaders falling hardest (history/2026-10-13, 10-14 and today). One case is an anecdote; the sentiment history needs more such splits before a rule can be written and tested.

**The forced side.** Index, stop and benchmark flows are what turn a mood into prices. We tested every calendar footprint of that flow (the London and Tokyo fixes, the EIA report, option expiry, the close auction, the first hour) and **all failed after costs** (failed.md: K-algo-001 to 005, K-fx-001, K-gold-001, K-energy-001). The exception is the New York open on the Nasdaq (below). The lesson: the forced flows are real but too small, too well known and too costly to trade as events.

## How the markets behave

**Trends persist when a larger timeframe agrees.** *Claim:* a trend signal is better when the next timeframe up points the same way. *Why:* most signals against the higher trend are wiggles that flip back and pay the round trip for nothing. *Evidence:* ours, strong (K-trends-008, supertrend_ema200_trend, placebo p 0.001 on 10Y). *Status:* **proven** (on BTCUSD and XAUUSD only: copies on indices, silver and ether failed, so the law is about the setup, not a universal).

**A rising index drifts upward into the close of its cash session.** *Why:* investors who must hold risk overnight are paid for it, in an uptrend. *Evidence:* ours (K-indices-005, GER40 at the Xetra close; the timing placebo passed; buying at that hour on any day earns nothing: the uptrend condition is the edge). *Status:* **proven** (for GER40; other indices under test).

**The Nasdaq open is a decision point; no other open is.** *Claim:* the direction of the first 5 minutes at the New York open carries to the day. *Evidence:* ours (K-trends-003, index_orb: 10Y +0.15R on 1,676 trades, placebo p 0.001), but fragile to slippage (break-even about 2 points a fill), and the same rule on gold, oil, bitcoin, the S&P and the DAX opens failed (K-gold-003). *Status:* **proven for NAS100, contradicted elsewhere.** Our real demo slippage on NAS100 is about ten times the model (SUMMARY flag W-SLIP): the largest open threat to this law's profit.

**Slow momentum is weaker than the books say.** *Claim:* 1-12-month moves continue (K-trends-001, Moskowitz et al.). *Evidence:* our tsmom_12m is near zero on ten years (10Y -0.01R a trade). *Status:* **contradicted as a stand-alone strategy** on our symbols; still plausible as a filter (under test).

**Levels, patterns and compression do not predict direction.** Round numbers, previous-day highs and lows, Camarilla pivots, multi-touch support, flags, pin bars, engulfing bars, inside bars, NR7 squeezes, double bottoms: all rejected by event studies on tens of thousands of events (failed.md: K-liquidity-001 to 005, K-volatility-003, the formation list). Several moved prices slightly (a double bottom: +0.07R before costs) but nothing paid after the spread. *Status:* **contradicted.** Why they feel true: the crowd remembers the hits and forgets the misses.

**Sessions matter for cost, not for direction.** Spreads and slippage jump exactly when breakouts fire (K-costs-003); London and the overlap carry the FX day's volume (K-sessions-001 failed as a direction signal). *Status:* the cost side is **proven**, the direction side **contradicted**.

## Technical laws: what works and what doesn't

What survives all our tests, and why (details: worked.md): **one rule on higher-timeframe agreement** (supertrend_ema200_trend), **one on the Nasdaq open** (index_orb), **one on an uptrend into the DAX's close** (ger40_h1_dual_ma_long_trend), plus two gold H4 breakouts that are *drift candidates*: their timing placebo says the decade's rise in gold earns the profit, not the breakout (PLAN.md). That is three proven strategies of the ten the owner wants. All three are trend or momentum in one direction of a persistent drift; **none is a reversal**. The mood laws above are our best chance of a different kind: strategies that earn from the crowd's mistakes at extremes, which a trend-follower cannot capture.

What fails, in one sentence each: calendar events and fixes (forced flows too small); chart patterns and levels (no information beyond the price); the first-hour momentum of oil and indices (no direction); gap fills and expiry pins (too few events or negative after costs). Our default for any new idea: assume it is a pattern the crowd remembers, and require the placebo to say otherwise.

**Open for tomorrow:** (1) the greed-side mood tests (K-mass-004) still lack events; (2) K-mass-006 answers within a day or two; (3) the mild-fear control (K-mass-005) leans the right way but needs the widened copy to reach 100 events; (4) the narrow-breadth pattern: history/ holds 13-15 October, and the first shock resolved in a contained flush, not a crash.
