# The Nature of Money

*A scientific report on how the markets work. Its proof is the profit of the strategies built on it.*

Written and rewritten once a day by the Researcher (RESEARCHER.md). Every law below states its status (proven,
under test, contradicted, not testable yet) and cites its test: proven rules in [worked.md](worked.md), disproven
ones in [failed.md](failed.md), the ones waiting in [under_test.md](under_test.md). Every past market state is kept,
dated, in [history/](history/).

**First edition:** 2026-10-13. **This edition:** 2026-10-14, Researcher (Opus 5.5).

## Introduction

Markets are crowds that must trade, with money that is borrowed, benchmarked or scared. A price move is only the footprint of that crowd: what it believes (mood), what it must do (margin, stops, mandates) and what it costs to act (spread and slippage). Anything that works is one of these three seen from a profitable side. So the report is organised the same way: the mood, the behaviour it leaves in prices, and then the strategies that survived our tests, which are the proof. Our test is hard on purpose: ten years of our broker's M1 data, costs included, at least 100 trades, a random-direction placebo, and no claim from the last six months. Most of what the books say fails it (failed.md); the short list that passes is below.

## The market now

*Edition of 2026-10-14, Researcher (Opus 5.5). Today's news file was complete; the previous state is saved in history/2026-10-13.md.*

**The state in one line (my reading):** the same inflation squeeze under a strong dollar, one day nearer its test: yields near multi-decade highs, a December Fed hike about 85-88% priced, oil bid by a Houthi strike on Saudi Aramco's headquarters, equities near records on a narrow base, crowd mood neutral-to-fearful. US CPI at 12:30 UTC today is the binary.

**Fear & Greed:** CNN's index is **45 (fear)** today, 46 at the previous close, 47 a week ago, 33 a month ago, 30 a year ago. The crypto index is **62 (greed)** (57 yesterday, 69 on Monday). Source: results/SENTIMENT.md.

**The crowd's attitude (my reading):** the split of 13 October deepened rather than closed. Junk-bond demand fell from 85 to 75 but is still extreme greed; safe-haven demand rose to 72 and momentum is 68: money still reaches for yield and for the leaders. Stock-price strength (10) and breadth (6) stay in extreme fear, options (33) show hedging, volatility (50) shows no panic. Read together: a narrow, confident group of buyers holds the index up while the average stock is already hurt and hedgers pay for protection. The month-ago value (33) means the mood recovered through the leaders only. In the crypto market, the mood is greed (62) after 169,781 traders and $812mn were liquidated in 24 hours: a greedy reading on a market that has just been flushed means the index lags the price (news file).

**What drives it:** inflation, not growth. The US 10-year yield is near 5.2% (a 24-year high), the dollar index near 102.3 after an 18-month high of 102.61, a Fed hike in September (the first in over three years). Oil (WTI about $94, Brent about $106.6) rises for a fifth session on the Aramco strike; the euro is capped by France's fiscal crisis (OAT-Bund spread about 160bp, widest since 2012); chips fall on China's memory-chip news. Gold (about $4,155) and silver (about $60) soften into the CPI print: the real rate, not fear, is what moves them (news file 2026-10-14).

**Our own evidence:** the Lab's newest backfills again favour slow structured families: keltner_breakout v5 and v6 (10Y +0.07R a trade, 5,674 and 3,454 trades) and supertrend_ema200_trend v8 (10Y +0.18R on 1,312) are positive; formation discovery produced noise; 17 reversal, pattern and level items were archived overnight (results/SINCE.md). The mood tests answered inconclusive (below).

**What changed since the last edition:** the regime held; CNN's mood slipped from neutral (46) to fear (45) on weaker junk-bond greed, breadth unchanged. My reading, not a signal.

**The calendar ahead:** US CPI today 14 October 12:30 UTC (headline expected 3.6% against 3.4% before); US PPI and retail sales on the 15th; Fed Chair Warsh and monthly options expiry on the 16th; France's budget vote on the 20th, Moody's on the 23rd; FOMC 27-28 October; BoJ 29-30 October; ECB 29 October.

## General laws: the psychology of the mass

**K-mass-001 · A panic is forced selling, so it rebounds.** *Claim:* after a one-day fall of more than 2.5 daily ATR, price recovers within a week. *Why:* margin calls and stop-outs sell regardless of value; when they are done, the price has overshot. *Evidence:* papers (De Bondt & Thaler; Brunnermeier & Pedersen); ours: the one-day test has too few events (39 on 23 symbols' ten years, 59 widened: +0.12 ATR excess, interval across 0), and the wider version with a volatility spike was inconclusive (trend_crash_rebound_wide, +0.05R a trade). A panic day is rare, so the law may be true and untradable. *Status:* **under test, inconclusive** (formation herd_climax_reversal, K-mass-001 in under_test.md).

**K-mass-002 · Euphoria exhausts itself.** *Claim:* after seven rising days in a row, the next week gives back part of the run. *Why:* a long run means extrapolating, overconfident buyers. *Evidence:* models (Barberis-Shleifer-Vishny; Daniel-Hirshleifer-Subrahmanyam); ours: 162 events, excess -0.02R, interval top +0.09, -0.09R a trade after costs (formation herd_euphoria_streak, failed.md). *Status:* **contradicted.** A streak of gains does not predict a fall; the crowd keeps buying (the same lesson as the failed short-horizon reversals).

**K-mass-003 · Extreme fear marks a buying chance, extreme greed does not mark a selling chance.** *Claim:* after CNN's index closes under 25, the S&P 500 and Nasdaq rise more often over the next 4 weeks than on random days. *Why:* fear forces de-risking; greed is slow and can persist. *Evidence:* Brown & Cliff, Baker & Wurgler. Ours (the engine now reads the index): the US test had 38 events (too few); its widened form (342 events, 23 symbols) gave +0.17 ATR excess, interval [-0.03, +0.37], +0.08R a trade after costs on 1,024, still inconclusive. The crypto version had 82 events and went the other way (excess -0.34, hit 24% against 35%): in crypto, extreme fear did not mark a bottom. *Status:* **under test, leaning supported for stocks, contradicted for crypto so far.** The mirror is K-mass-004, now under test (formations crypto_extreme_greed_pullback, fear_index_extreme_greed_pullback).

**K-mass-004 · Extreme greed does not mark a selling chance.** *Claim:* after the index closes above 75, a short does no better than at random. *Why:* greed is slow, and momentum keeps buyers in. *Status:* **under test** (K-mass-004).

**Narrow leadership is fragile (my observation, today, not yet a law).** If the next sentiment histories show many days with extreme fear in breadth and greed in junk bonds, a law about how long such splits last and how they end can be written and tested on sentiment.csv; the history folder (knowledge/history/) starts today for exactly this.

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

**Open for tomorrow:** (1) the greed-side mood tests (K-mass-004) answer within a day or two; (2) the stock mood laws still need more than five years of index history, so the widened tests are the ones to watch; (3) a law about narrow breadth needs weeks of history: history/ now holds 13 and 14 October; (4) today's CPI is the first shock to a narrow, hedged market: see tomorrow's state.