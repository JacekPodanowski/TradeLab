# gold-session-and-calendar-rules-after-costs

Searched: web (gold session/calendar seasonality, day-of-week, turn-of-the-month), GitHub repos, MQL5 blogs, practitioner blogs. Result: 5 items (3 strategies with draft files, 1 rule, 1 not-to-trade). Blocked or empty sites: quantifiedstrategies.com (reCAPTCHA), mql5.com forum post 404.

Cost basis (XAUUSD, costs.md): round trip = spread 0.15 + commission 0.07 + slippage 2 x 0.1 = **0.42** price units (~0.011% at $4,000); + swap 0.45 per night held long (triple on Wednesday). The "4x round trip" survival floor is ~1.7 units (~0.042%). One held night adds ~0.45, so a 1-night hold costs ~0.87 units (~0.022%).

## 1 · STRATEGY · Gold Friday calendar long (buy Thursday US close, sell Friday close)
**Rules:** Long XAUUSD only, H1. Enter at Thursday ~21:00 UTC, exit at Friday ~21:00 UTC (1 night). No filter in the source; draft uses a wide 5-ATR stop (source has no stop).
**Source:** evtradelabs.com, "XAUUSD seasonality: day, month, session" (link below); edgelabtrading.com, "Friday gold strategy".
**Evidence:** evtradelabs, 23y M1 (2003-2026): Friday mean +0.104%, win 56.8%, p=0.002. EdgeLab, 21y GLD: Fri +0.109% vs Mon +0.009%, 56% up, 1,088 trades; **net of a 0.10% round trip = CAGR ~0.0%, Sharpe 0.05**; VIX>20 filter lifts Sharpe to 0.23; effect decaying (2005-11 +0.213% -> 2019-26 +0.041%). Weekday overlap: `xauusd_friday_long` was an earlier draft (name reused), not in the failed list.
**Critique:** ~0.10% gross is close to the 0.10% cost EdgeLab assumed, so their "nets to zero" is a cost statement, not a no-edge one. Our round trip (~0.022% with one night) is ~8x smaller. Effect is decaying and partly a long-gold bull-market artifact; VIX filter needs data we may not have.
**Survives costs?** Yes, plausibly: gross ~0.10%/trade vs ~0.022% cost -> net ~0.08%/trade, well above the 4x floor, if the recent +0.04% Friday still holds.
**Next step:** Test on XAUUSD H1 2016+, long-only, Thu 21:00->Fri 21:00; measure net per trade and the last-5-years subset; try the VIX>20 gate and a Monday-close exit as variants.
**File:** strategies/gold_friday_calendar_long/v1.tsf.yaml

## 2 · STRATEGY · Gold turn-of-month long
**Rules:** Long XAUUSD, H1. Enter near the close of the last trading day of the month (~21:00 UTC), exit ~2 trading days later (2nd trading day of next month); draft holds 46 H1 bars. Wide 4-ATR stop (source has none). Days all, one trade per month.
**Source:** seasonax.com, "How Does Gold Perform Around the Turn of the Month?" and "Gold Performance Over the Year and the Month" (Dimitri Speck).
**Evidence:** seasonax event study: window = close of month to 2nd day of next month. Annualized return ~32% since the effect appeared (~2006), vs gold's own <8% average gain; the 5-year version: two days average +0.70% (=119.87% annualized). Author's own verdict: "the effect is there, but it's not strong." No cost test published. Not a live/out-of-sample result.
**Critique:** Vendor chart, no trade list, no costs, no p-value; explicit selection after 2006; the two-day window is inconsistent between the two articles (0.70% over 5y vs 32% annualized over ~19y). Turn-of-month on equities (nas100_turn_of_month) already failed for the Lab, so this only earns a look because the market is different (gold).
**Survives costs?** Marginal: a 2-night hold costs ~1.3 units (~0.033%); the recent per-event edge is likely well under the 5-year 0.70% headline and may be near that floor. Worth one test, not a conviction.
**Next step:** Test 2016+ XAUUSD H1, enter last trading day close, exit after 2 trading days; report net per event and the 2016-2020 vs 2021-2026 split (to check the post-2006 selection story).
**File:** strategies/gold_turn_of_month/v1.tsf.yaml

## 3 · STRATEGY · Gold Friday reversal after Thursday
**Rules:** XAUUSD H1, Fridays only. If Thursday's daily candle closed below its open, go long at Friday open; if above, go short. Exit at Friday close; 3-ATR stop in the draft (source uses no SL/TP, exit at day close).
**Source:** mql5.com, "Day of the week as an entry factor", blog post 771715.
**Evidence:** Author reports a Friday after-Thursday reversal on XAUUSD D1, no SL/TP, exit at day close: base PF 1.22 / win 56%; optimized PF 1.31 / win 50%. No stated period in the summary and no cost figure.
**Critique:** A weekly seasonal that overlaps the Friday/Thursday-direction family (`gbpusd_friday_london_short`, `pre_holiday_friday_up` failed); PF 1.22 with 50-56% win is thin and easily inside costs; no OOS, no trade count, no period.
**Survives costs?** Unclear: a ~1-night hold needs ~0.022%; a PF of 1.22 on a day-close exit implies an average win/loss gap that may or may not clear that. Test before trusting.
**Next step:** Test on 2016+ XAUUSD H1 (or D1 context) with exit at Friday close; compare the reversal side against its inverse (if the inverse also looks fine, there is no edge).
**File:** strategies/gold_friday_reversal/v1.tsf.yaml

## 4 · RULE · Gold session volatility and direction profile (+ ADR-exhaustion filter)
**Rules (usable filters, not a full strategy):**
- Asian session (00:00-07:00 UTC): quiet, small range; a tiny positive drift exists but it is the failed `xauusd_asia_drift`; treat Asia as range, not trend.
- London: negative average return in the 23y table; the session-open move is not a directional edge (cross-session momentum `gold_cross_session_momentum` already rejected).
- NY: highest range, no reliable direction (both `gold_ny_open_drift` and `us_open_orb` on gold failed).
- Volatility filter: skip continuation entries once the day's range has exceeded ~130% of the 20-day ADR (avoid buying exhaustion).
**Source:** evtradelabs.com, "XAUUSD seasonality: day, month, session" (23y M1, 2003-2026).
**Evidence:** Asian 00:00-07:00 UTC drift +0.0288%/day, p<0.001, but small; London mean negative; day-of-week x session: Wed x Asia +0.043%, Fri late-NY +0.044% (both tiny). ADR-exhaustion is a practitioner filter echoed on MQL5.
**Critique:** The drift numbers are far below costs (Asia +0.029% vs 4x floor ~0.042%); the useful part is the risk/volatility profile, not a directional signal. Single-vendor stats.
**Survives costs?** Only as a filter: use "Asia = range, NY = range, fade London continuation, stop adding risk after 130% ADR." No standalone trade here clears costs.
**Next step:** Add the ADR<130% condition as a filter to any intraday gold continuation test; do not trade the session drifts directly.
**File:** none (a filter, not complete entry/stop/exit rules)

## 5 · NOT-TO-TRADE · Gold FOMC-day directional rules and gold fix-time windows
**Rules:** Do not open a gold strategy keyed only to "FOMC day" or to a fix time (London PM fix, WMR 16:00) expecting a directional drift.
**Source:** none opened with exact gold-FOMC rules and after-cost results; the only documented calendar effect is the pre-FOMC announcement drift in **equities**, already failed here (known.md). Fix-time drift is dead (`fx_post_fix_drift` -0.03R/tr after costs; intraday time windows lose to the spread alone).
**Evidence:** known.md: pre-FOMC drift failed; `fx_post_fix_drift` -0.03R/tr on 1,536 trades; gold fix windows are flat/negative in the 23y session table.
**Critique:** A gold FOMC edge, if any, is in the surprise vs consensus (excluded data) and in volatility timing, not a day label; the day-label version also collides with the Wednesday triple-swap cost for any held position.
**Survives costs?** No as specified. Only volatility (wider stops / smaller size around FOMC) is defensible.
**Next step:** Do not test a bare "FOMC day" directional rule; if desired, test an FOMC-day volatility (range-expansion) claim instead, which needs no consensus data.
**File:** none (not-to-trade)

## Good places for future searches
- https://evtradelabs.com/blog/xauusd-seasonality-day-month-session : clean 23y gold day/month/session table (opened; more pages likely).
- https://www.seasonax.com/how-does-gold-perform-around-the-turn-of-the-month : gold calendar event studies (opened).
- https://github.com/JuliusScheuerer/tsmom-backtest : session momentum with an explicit 0/0.5/1% fee sweep on XAUUSD (opened; the London attempt-1 leg stays positive even at 1% risk-fee).
- https://www.mql5.com/en/blogs/post/771715 : day-of-week entry factors on XAUUSD (opened).
- https://www.quantifiedstrategies.com : gold/seasonality backtests - BLOCKED (reCAPTCHA), only snippets available.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `gold_friday_calendar_long` (strategy): Imported: `strategies/gold_friday_calendar_long/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `gold_turn_of_month` (strategy): Imported: `strategies/gold_turn_of_month/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `gold_friday_reversal` (strategy): Imported: `strategies/gold_friday_reversal/v1.tsf.yaml`, untested; the Lab tests it by itself
