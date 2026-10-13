# The Nature of Money

*A scientific report on how the markets work. Its proof is the profit of the strategies built on it.*

Written and rewritten once a day by the Researcher (RESEARCHER.md). Every law below states its status (proven,
under test, contradicted, not testable yet) and cites its test: proven rules in [worked.md](worked.md), disproven
ones in [failed.md](failed.md), the ones waiting in [under_test.md](under_test.md). Every past market state is kept,
dated, in [history/](history/).

**First edition:** the Researcher's first run (2026-10-13, 06:00 Polish time).

## Introduction

Markets are crowds that must trade, with money that is borrowed, benchmarked or scared. A price move is only the footprint of that crowd: what it believes (mood), what it must do (margin, stops, mandates) and what it costs to act (spread and slippage). Anything that works is one of these three seen from a profitable side. So the report is organised the same way: the mood, the behaviour it leaves in prices, and then the strategies that survived our tests, which are the proof. Our test is hard on purpose: ten years of our broker's M1 data, costs included, at least 100 trades, a random-direction placebo, and no claim from the last six months. Most of what the books say fails it (failed.md); the short list that passes is below.

## The market now

*Edition of 2026-10-13, Researcher (Sonnet 5.5). The first edition: there is no earlier state to compare with, and today's news file was complete.*

**The state in one line (my reading):** a risk-off squeeze under a strong dollar: yields at multi-decade highs, a hawkish Fed, oil bid by Middle East supply risk, equities split (energy and banks up, semiconductors down) rather than sold, crowd mood neutral.

**Fear & Greed:** CNN's index is **46 (neutral)** today, 45 at the previous close, 44 a week ago, 33 a month ago, 30 a year ago. The crypto index is **57 (greed)** (64 and 61 over the weekend, 69 on Monday). Source: results/SENTIMENT.md.

**The crowd's attitude (my reading of the seven indicators):** the headline is neutral but the parts disagree sharply. Junk-bond demand is in extreme greed (85) and safe-haven demand in greed (69), momentum in greed (70): money is still reaching for yield and for the index's leaders. Yet stock-price strength (8) and breadth (4) are in extreme fear: very few stocks are rising with the index, so the rise rests on a few names and the average stock is in a bear market. Options (35, fear) show hedging, volatility (50) shows no panic. Read together: the buyers are concentrated and confident, the broad crowd is already hurt, and hedgers are paying for protection. A month ago the index was 33: the mood has recovered through the leaders, not through breadth, which is the pattern in which a narrow rally is most exposed to a shock (the semiconductor fall on 12 October is the first test).

**What drives it:** inflation, not growth. The US 10-year yield is near 5.24% (a 24-year high) and the dollar index at an 18-month high; a Fed voter said on 12 October that rates must rise further and the market prices about 88% for a hike by December. The euro (2026 low near 1.1155) is hit by a widening French-German bond spread, the yen by the dollar's push through its 200-day average (USDJPY ~158.6). Oil (WTI $93.74, Brent $106.65) rises on a missile attack on Riyadh and tanker strikes near Hormuz. Gold (~$4,170) falls with the dollar and real yields although geopolitics is hot: fear is not what moves it today, the real rate is (news file 2026-10-13).

**Our own evidence:** the demo account is flat (-0.02% in 7 days; most variants under 30 trades, so nothing is concluded). The Lab's newest backfills favour the slow, structured families: keltner_breakout v3 (10Y +0.05R a trade, 5,209 trades), index_orb v4 (10Y +0.15R, 1,676) and vwap_trend_pullback v1 (10Y +0.07R) are positive; formation discovery produced mostly noise (168 items archived overnight, the new ones inconclusive at about +0.06 ATR before costs). Trend and breakout families are the ones paying; reversal and pattern families are the ones failing (results/SINCE.md).

**What changed since the last edition:** nothing to compare yet. The inflation scare and the narrow rally are my reading of this day.

**The calendar ahead:** US CPI on 14 October (headline expected 3.6-3.7%, prior 3.4%) is the week's binary; US retail sales and PPI on the 15th; Fed chair Warsh speaks on the 16th (also monthly options expiry); FOMC 27-28 October; ECB 29 October; BoE 5 November.

## General laws: the psychology of the mass

**K-mass-001 · A panic is forced selling, so it rebounds.** *Claim:* after a one-day fall of more than 2.5 daily ATR, price recovers within a week. *Why:* margin calls and stop-outs sell regardless of value; when they are done, the price has overshot. *Evidence:* papers (De Bondt & Thaler; Brunnermeier & Pedersen); ours: the wider version, a fall with a volatility spike, was inconclusive (formation trend_crash_rebound_wide, +0.05R a trade, interval across 0). *Status:* **under test** (formation herd_climax_reversal).

**K-mass-002 · Euphoria exhausts itself.** *Claim:* after seven rising days in a row, the next week gives back part of the run. *Why:* a long run means extrapolating, overconfident buyers; the next buyers are the late ones, with no one left to bring in. *Evidence:* models (Barberis-Shleifer-Vishny; Daniel-Hirshleifer-Subrahmanyam); against it, our short-horizon reversal tests did not pay (failed.md: nas100_down_week_long, nas100_three_down_days). *Status:* **under test** (formation herd_euphoria_streak).

**K-mass-003 · Extreme fear marks a buying chance, extreme greed does not mark a selling chance.** *Claim:* after CNN's index closes under 25, the S&P 500 rises more often over the next 20 days than on random days; above 75 the mirror is weak. *Why:* fear forces de-risking; greed is slow and can persist. *Evidence:* Brown & Cliff, Baker & Wurgler. Our history is short (since 2021, one regime of rate rises). *Status:* **not testable yet** (the engine cannot read sentiment; PLAN.md → For the Developer).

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

**Open for tomorrow:** (1) the first two mood tests (K-mass-001 and 002) answer within a day or two on 10 years of events; (2) K-mass-003 needs a sentiment condition in the engine; (3) a law about narrow breadth needs a few weeks of history.
