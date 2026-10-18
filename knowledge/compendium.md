# The Nature of Money

*A scientific report on how the markets work. Its proof is the profit of the strategies built on it.*

Written and rewritten once a day by the Researcher (RESEARCHER.md). Every law below states its status (proven,
under test, contradicted, not testable yet) and cites its test: proven rules in [worked.md](worked.md), disproven
ones in [failed.md](failed.md), the ones waiting in [under_test.md](under_test.md). Every past market state is kept,
dated, in [history/](history/).

**First edition:** 2026-10-13. **This edition:** 2026-10-18, Researcher (Sonnet 5.5).

## Introduction

Markets are crowds that must trade, with money that is borrowed, benchmarked or scared. A price move is only the footprint of that crowd: what it believes (mood), what it must do (margin, stops, mandates) and what it costs to act (spread and slippage). Anything that works is one of these three seen from a profitable side. So the report is organised the same way: the mood, the behaviour it leaves in prices, and then the strategies that survived our tests, which are the proof. Our test is hard on purpose: ten years of our broker's M1 data, costs included, at least 100 trades, a random-direction placebo, and no claim from the last six months. Most of what the books say fails it (failed.md); the short list that passes is below.

## The market now

*Edition of 2026-10-18 (a Sunday: no market session since the last edition), Researcher (Sonnet 5.5). The news file is Saturday's, written about Friday's close; the previous state is saved in history/2026-10-17.md.*

**The state in one line (my reading):** unchanged since Friday's close: broad risk-off after the tech flush (Nasdaq -2.15%, S&P 500 -1.09% to 7,659, VIX +21% to about 20), a softer dollar and the 10-year near 5.10%; the weekend gives the crowd two days to decide whether Friday was the capitulation or the first leg.

**Fear & Greed:** CNN's index is **18 (extreme fear)** at Friday's close, 32 the day before, 46 a week ago, 27 a month ago, 23 a year ago. The crypto index is **53 (neutral)** (55 yesterday, 63 on Friday): it trades through the weekend, so it is the only crowd that has already moved. Source: results/SENTIMENT.md, results/data/sentiment.csv.

**The crowd's attitude (my reading):** six of CNN's seven indicators sit in extreme fear (volatility 4, strength 12, breadth 12, options 16, safe haven 15, momentum 24); junk-bond demand (43) is the only one outside it. The stock crowd has bought its hedges and cut its risk; the crypto crowd, open all weekend, has already shed its greed (63 to 53) without panic. If Monday opens lower with the stock index still under 25, that is the streak of K-mass-007; a recovery above 25 within days would make Friday the spike.

**What drives it:** fear of an AI-valuation unwind on top of hot inflation (US CPI 3.7%, PPI 6.3%, euro-area HICP 3.8%) with high rates (Fed funds 4.00%, 10-year 5.10%) and oil near $96 on Middle East attacks. The Fed chair refused to signal the 28 October decision (about 15% odds of a hike), which softened the dollar.

**Our own evidence:** the Lab's overnight backfills favour the trend rules sized by the year's move: keltner_breakout v13 (10Y +0.19R a trade on 1,721) and supertrend_ema200_trend v14 (+0.27R on 717) are new leaders, and two rules that earned recently but lost over ten years (gold_pullback_window, rsi_trend_pullback) were archived. Mean-reversion and pullback rules keep losing over the decade. My reading: in a falling, fearful stock market, trend rules are the winning kind of strategy on our data, and nothing in the data says to buy dips by rule.

**What changed since the last edition:** nothing in prices (weekend); the crypto crowd cooled from greed to neutral.

**The calendar ahead:** 19 Oct bill auctions; 20 Oct German ZEW (expected 25.8 from 34.7), PBoC; 21 Oct VIX options expiry; 23 Oct flash PMIs, Michigan sentiment; FOMC and BoC 28 Oct, ECB and BoE 29 Oct, BoJ 30 Oct.

## General laws: the psychology of the mass

**K-mass-001 · A panic is forced selling, so it rebounds.** *Claim:* after a one-day fall of more than 2.5 daily ATR, price recovers within a week. *Why:* margin calls and stop-outs sell regardless of value; when they are done, the price has overshot. *Evidence:* papers (De Bondt & Thaler; Brunnermeier & Pedersen); ours: the one-day test has too few events (39 on 23 symbols' ten years, 59 widened: +0.12 ATR excess, interval across 0), and the wider version with a volatility spike was inconclusive (trend_crash_rebound_wide, +0.05R a trade). A panic day is rare, so the law may be true and untradable. *Status:* **under test, inconclusive** (formation herd_climax_reversal, K-mass-001 in under_test.md).

**K-mass-002 · Euphoria exhausts itself.** *Claim:* after seven rising days in a row, the next week gives back part of the run. *Why:* a long run means extrapolating, overconfident buyers. *Evidence:* models (Barberis-Shleifer-Vishny; Daniel-Hirshleifer-Subrahmanyam); ours: 162 events, excess -0.02R, interval top +0.09, -0.09R a trade after costs (formation herd_euphoria_streak, failed.md). *Status:* **contradicted.** A streak of gains does not predict a fall; the crowd keeps buying (the same lesson as the failed short-horizon reversals).

**K-mass-003 · Extreme fear marks a buying chance, extreme greed does not mark a selling chance.** *Claim:* after CNN's index closes under 25, the S&P 500 and Nasdaq rise more often over the next 4 weeks than on random days. *Why:* fear forces de-risking; greed is slow and can persist. *Evidence:* Brown & Cliff, Baker & Wurgler. Ours (the engine now reads the index): the US test had 38 events (too few); its widened form (342 events, 23 symbols) gave +0.17 ATR excess, interval [-0.03, +0.37], +0.08R a trade after costs on 1,024, still inconclusive. The crypto version had 82 events and went the other way (excess -0.34, hit 24% against 35%): in crypto, extreme fear did not mark a bottom. *Status:* **under test, leaning supported for stocks, contradicted for crypto so far.** The mirror is K-mass-004, now under test (formations crypto_extreme_greed_pullback, fear_index_extreme_greed_pullback).

**K-mass-004 · Extreme greed does not mark a selling chance.** *Claim:* after the index closes above 75, a short does no better than at random. *Why:* greed is slow, and momentum keeps buyers in. *Evidence:* ours: both versions answered with too few events (US stocks 20, crypto 42, widened 70: +0.12 ATR excess, interval [-0.29, +0.52]); no verdict. *Status:* **under test, too few events** (K-mass-004).

**K-mass-005 · Only extreme fear pays, not mild fear.** *Claim:* after CNN's index closes between 25 and 40, US stocks do no better over the next 4 weeks than on random days. *Why:* mild fear is the normal state of an ordinary correction; forced sellers appear only at the extreme. If mild fear pays as much as extreme fear (K-mass-003), the edge is just stocks' upward drift. *Evidence:* ours: 66 events (too few), the long reached its 2-ATR target in 24% of cases against 38% at random closes, excess -0.43 R, interval [-0.76, -0.10]. Mild fear was a worse time to buy than a random day, so the buying edge in K-mass-003 is not the drift of stocks. *Status:* **under test, leaning supported** (formation fear_index_mild_fear_control, archived as needs_more_data; K-mass-005). Today's reading, 32, is in this zone.

**K-mass-006 · A sudden collapse of the mood is forced de-risking and unwinds.** *Claim:* after the index falls 8 points or more in a day, US stocks reach a 2-ATR gain before a 1-ATR loss within 4 weeks more often than at random closes. *Why:* a one-day drop is hedges bought at once and positions cut by rules, not a slow change of view; when the forced part is done the price has no sellers left. It differs from K-mass-003 (a level) in testing the speed. *Evidence:* ours: 64 events on the US indices (too few); the widened copy on 23 symbols had 576 events: excess -0.01 R, interval [-0.18, +0.15], +0.04R a trade after costs on 896 (results/formations/INDEX.md). The drop itself carries no information: the crowd's speed of falling does not tell where it stops. *Status:* **under test, inconclusive (leaning contradicted)** (K-mass-006). 14 and 16 October (45 to 27, 30 to 18) are two more cases; the second came with prices still falling.

**K-mass-007 · Extreme fear is a streak, not a spike.** *Claim:* once CNN's index closes under 25, it stays under 40 for at least five more trading days in most cases. *Why:* a crowd that has de-risked cannot re-risk at once (mandates, risk limits, loss aversion keep it away), so the mood recovers slowly while the price may recover first. *Evidence:* none yet; the sentiment history since 2021 can answer it. If true, a mood strategy should not buy the first extreme-fear close but wait for the recovery of the index, and K-mass-003's buying chance is about the end of the streak. *Status:* **not testable yet** (needs a mood-history statistic; PLAN.md For the Developer) (K-mass-007).

**Narrow leadership is fragile (observed, now confirmed once, not yet a law).** On 13-14 October breadth sat in extreme fear while junk-bond demand and momentum were in greed; the first rate shock (a hot CPI) resolved it downward, with the leaders falling hardest (history/2026-10-13, 10-14 and today). One case is an anecdote; the sentiment history needs more such splits before a rule can be written and tested.

**The forced side.** Index, stop and benchmark flows are what turn a mood into prices. We tested every calendar footprint of that flow (the London and Tokyo fixes, the EIA report, option expiry, the close auction, the first hour) and **all failed after costs** (failed.md: K-algo-001 to 005, K-fx-001, K-gold-001, K-energy-001). The exception is the New York open on the Nasdaq (below). The lesson: the forced flows are real but too small, too well known and too costly to trade as events.

## How the markets behave

**Trends persist when a larger timeframe agrees.** *Claim:* a trend signal is better when the next timeframe up points the same way. *Why:* most signals against the higher trend are wiggles that flip back and pay the round trip for nothing. *Evidence:* ours, strong (K-trends-008, supertrend_ema200_trend, placebo p 0.001 on 10Y). *Status:* **proven** (on BTCUSD and XAUUSD only: copies on indices, silver and ether failed, so the law is about the setup, not a universal).

**A rising index drifts upward into the close of its cash session.** *Why:* investors who must hold risk overnight are paid for it, in an uptrend. *Evidence:* ours (K-indices-005, GER40 at the Xetra close; the timing placebo passed; buying at that hour on any day earns nothing: the uptrend condition is the edge). *Status:* **proven** (for GER40; other indices under test).

**The Nasdaq open is a decision point; no other open is.** *Claim:* the direction of the first 5 minutes at the New York open carries to the day. *Evidence:* ours (K-trends-003, index_orb: 10Y +0.15R on 1,676 trades, placebo p 0.001), but fragile to slippage (break-even about 2 points a fill), and the same rule on gold, oil, bitcoin, the S&P and the DAX opens failed (K-gold-003). *Status:* **proven for NAS100, contradicted elsewhere.** Our real demo slippage on NAS100 is about ten times the model (SUMMARY flag W-SLIP): the largest open threat to this law's profit.

**Trend profit grows with the size of the year's move.** *Claim:* a breakout in the direction of the 12-month return earns more the larger that return, and breaks against the year earn nothing. *Why:* a large yearly move is a crowd with a story (slow diffusion of news, benchmark and mandate buying, herding into winners) that keeps adding; a small move is noise the crowd has not yet joined. *Evidence:* ours: keltner_breakout's breaks with the year earn +0.12R a trade over 10Y, against the year -0.03R; sized by the move (above +25%) +0.22R; in units of the market's own volatility the cut is cleaner (keltner v13 +0.19R on 1,721; supertrend v14 +0.27R on 717); on the new markets and on pullback rules it fails (K-trends-011, K-trends-001). The mechanism matches the published time-series momentum result (Moskowitz, Ooi & Pedersen). *Status:* **under test, supported on gold, crypto and the trend families; not on the other markets** (K-trends-011).

**Slow momentum is weaker than the books say.** *Claim:* 1-12-month moves continue (K-trends-001, Moskowitz et al.). *Evidence:* our tsmom_12m is near zero on ten years (10Y -0.01R a trade). *Status:* **contradicted as a stand-alone strategy** on our symbols; still plausible as a filter (under test).

**Levels, patterns and compression do not predict direction.** Round numbers, previous-day highs and lows, Camarilla pivots, multi-touch support, flags, pin bars, engulfing bars, inside bars, NR7 squeezes, double bottoms: all rejected by event studies on tens of thousands of events (failed.md: K-liquidity-001 to 005, K-volatility-003, the formation list). Several moved prices slightly (a double bottom: +0.07R before costs) but nothing paid after the spread. *Status:* **contradicted.** Why they feel true: the crowd remembers the hits and forgets the misses.

**Sessions matter for cost, not for direction.** Spreads and slippage jump exactly when breakouts fire (K-costs-003); London and the overlap carry the FX day's volume (K-sessions-001 failed as a direction signal). *Status:* the cost side is **proven**, the direction side **contradicted**.

## Technical laws: what works and what doesn't

What survives all our tests, and why (details: worked.md): **one rule on higher-timeframe agreement** (supertrend_ema200_trend), **one on the Nasdaq open** (index_orb), **one on an uptrend into the DAX's close** (ger40_h1_dual_ma_long_trend), plus two gold H4 breakouts that are *drift candidates*: their timing placebo says the decade's rise in gold earns the profit, not the breakout (PLAN.md). That is three proven strategies of the ten the owner wants. All three are trend or momentum in one direction of a persistent drift; **none is a reversal**. The mood laws above are our best chance of a different kind: strategies that earn from the crowd's mistakes at extremes, which a trend-follower cannot capture.

What fails, in one sentence each: calendar events and fixes (forced flows too small); chart patterns and levels (no information beyond the price); the first-hour momentum of oil and indices (no direction); gap fills and expiry pins (too few events or negative after costs). Our default for any new idea: assume it is a pattern the crowd remembers, and require the placebo to say otherwise.

**Open for tomorrow:** (1) the greed-side mood tests (K-mass-004) still lack events; (2) K-mass-003 has its live case (18 on 16 October); the widened test still reads inconclusive (+0.17 ATR, interval across 0), the next weeks' prices decide it; Monday's open shows whether the extreme is a streak (K-mass-007) or a spike; (3) the mild-fear control (K-mass-005) leans the right way but needs the widened copy to reach 100 events; (4) K-mass-007 (the streak) waits for a mood-history statistic.
