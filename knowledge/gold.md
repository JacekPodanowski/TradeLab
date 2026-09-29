# Gold: XAUUSD

Volatility after up moves: K-volatility-004. Round numbers in general: K-liquidity-001.

### K-gold-001 · The London PM fixing moves gold in its first minutes
**Rule:** In the first minutes after the London PM gold fixing began (15:00 London), gold futures and GLD showed unusual volume and moved in the direction of the eventual fix, before its result was public.
**Applies to:** XAUUSD, M1-M5, 15:00-15:30 London (also the AM auction at 10:30 London).
**Source:** Caminschi, A. & Heaney, R. (2014), Fixing a Leaky Fixing: Short-Term Market Reactions to the London PM Gold Price Fixing, Journal of Futures Markets 34(11); 2010-2012. The fixing became the LBMA Gold Price auction (ICE) in 2015, which may have changed this.
**Evidence:** paper → formations/gold_pm_auction_move.yaml (untested)
**Use:** don't read a fix-time spike as a liquidity sweep (pdh_pdl_sweep on XAUUSD); the AM auction falls inside london_breakout's window: check that its gold results aren't fixing noise.

### K-gold-002 · Round $100 levels slow gold down
**Rule:** Gold prices approach round $100 levels (and, more weakly, $10 levels) more slowly and cluster below them more than a random walk would: psychological barriers.
**Applies to:** XAUUSD; daily in the source, intraday is our extension.
**Source:** Aggarwal, R. & Lucey, B.M. (2007), Psychological Barriers in Gold Prices? (journal details not re-checked).
**Evidence:** paper → formations/round_number_reaction_gold.yaml (untested)
**Use:** avoid gold targets just beyond a round $50/$100 level, and entries into one; the trend families (ema_pullback, donchian_trend, supertrend_adx) may get chopped there.
