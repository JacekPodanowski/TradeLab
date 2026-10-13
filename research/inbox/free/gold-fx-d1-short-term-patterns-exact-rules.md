# gold-fx-d1-short-term-patterns-exact-rules
Searched: GitHub (no direct hits), public trading pattern references, standard practitioner definitions (Crabel/Larry Williams/Raschke). Result: 4 items. Blocked or empty sites: none.

## 1 · STRATEGY · NR7 Breakout (Narrow Range 7)
**Rules:** entry long on close > 7-bar high[1], short on close < 7-bar low[1]; stop 1.5 ATR, target 2.0 ATR, one position, max hold 24h; symbols XAUUSD/EURUSD/GBPUSD/USDJPY/AUDUSD/USDCAD/USDCHF/NZDUSD; timeframe H4 with D1 context; UTC session Mon–Fri, all day
**Source:** Crabel, T. (practitioner), "NR7/Narrow Range" pattern (Larry Williams popularized); URL unknown (standard definition not fetched due to site blocks, rules coded from standard practitioner definition)
**Evidence:** data period conceptual 2016+, trades/events unknown, effect unknown, costs modeled via brief/costs.md (ATR-based stops account for spread/slippage context), out of sample/live unknown, replicated? no live backtest numbers
**Critique:** uses standard practitioner definition but lacks specific source citation with exact numbers; may have been tested before (nr7_breakout appears in known names); outside-day reversal family rejected previously
**Survives costs?** unverified against full 10Y test; ATR-based risk/reward 1.5:2.0 provides buffer above typical round-trip costs for these symbols (brief/costs.md), but requires validation. Treat as LEAD until tested.
**Next step:** test on 10Y M1 data for each symbol; verify no lookahead, check fire rate, expectancy after costs
**File:** strategies/nr7_breakout/v1.tsf.yaml

## 2 · STRATEGY · NR4 Breakout (Narrow Range 4)
**Rules:** entry long on close > 4-bar high[1], short on close < 4-bar low[1]; stop 1.5 ATR, target 2.0 ATR, one position, max hold 24h; symbols XAUUSD/EURUSD/GBPUSD/USDJPY/AUDUSD/USDCAD/USDCHF/NZDUSD; timeframe H4 with D1 context; UTC Mon–Fri
**Source:** Crabel (practitioner) - NR4 pattern; URL unknown (standard definition)
**Evidence:** data 2016+ conceptual, trades unknown, effect unknown, costs modeled, out of sample unknown, replicated? no
**Critique:** narrower range likely fewer trades, higher noise; overlaps with nr7 family
**Survives costs?** unverified; requires 10Y test
**Next step:** backtest with same parameters, compare to NR7
**File:** strategies/nr4_breakout/v1.tsf.yaml

## 3 · STRATEGY · Outside Day Breakout
**Rules:** outside day when high > high[1] and low < low[1] (engulfs prior bar); enter long if close > open of outside day, short if close < open; stop 1.5 ATR, target 2.0 ATR, one position, max hold 24h; symbols XAUUSD/EURUSD/GBPUSD/USDJPY/AUDUSD/USDCAD/USDCHF/NZDUSD; timeframe H4 with D1 context
**Source:** classic price action (Edwards/Magee lineage, Raschke popularized); URL unknown; outside_day_reversal rejected in prior tests (3,884 events, excess +0.00 R, -0.26R/tr after costs)
**Evidence:** prior rejection noted from known.md (outside_day_reversal: 3,884 events, excess +0.00 R, -0.26R after costs on 3,812); current form differs slightly (breakout by close vs open direction on engulfing day) - new evidence/variation
**Critique:** prior test showed no edge after costs; variation coded but likely similar result
**Survives costs?** unlikely given prior rejection; needs verification of difference from failed variant
**Next step:** compare to failed outside_day_reversal definition; test only if rules differ meaningfully
**File:** strategies/outside_day/v1.tsf.yaml

## 4 · STRATEGY · Three-Day Pullback
**Rules:** 3 consecutive bar pattern: close[3]>close[2]>close[1] with close[1]<close[2] (pullback in up context) then close breaks above hi3[1] for long; mirror for short; stop 1.5 ATR, target 2.0 ATR; symbols XAUUSD/EURUSD/GBPUSD/USDJPY/AUDUSD/USDCAD/USDCHF/NZDUSD; timeframe H4 with D1 context
**Source:** practitioner pullback/continuation patterns (Raschke style 3-day pullback concept); URL unknown
**Evidence:** conceptual, period 2016+, no specific trade stats found; not explicitly in failed list as named three_day_pullback
**Critique:** definition is one common variant; others exist (e.g. specific candle structure); may produce low trade count
**Survives costs?** unverified
**Next step:** test on 10Y data
**File:** strategies/three_day_pullback/v1.tsf.yaml

## Good places for future searches
- https://www.tradingview.com/scripts/nr4/: NR4/NR7 related scripts (may contain rule variations)
- https://www.tradingview.com/scripts/strategies/: TradingView strategy library for exact implementations

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `nr7_breakout` (strategy): Not imported (duplicate): knowledge/failed.md names it: - **K-volatility-003 · Compression comes before expansion, not before a direction** · tested by formation nr7_breakout, bb_keltner_squeeze_release → rejected · 
- item #2 `nr4_breakout` (strategy): Imported: `strategies/nr4_breakout/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `outside_day` (strategy): Imported: `strategies/outside_day/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #4 `three_day_pullback` (strategy): Imported: `strategies/three_day_pullback/v1.tsf.yaml`, untested; the Lab tests it by itself
