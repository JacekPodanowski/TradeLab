# tokyo-fix-usdjpy-daily-flow-evidence-beyond-gotobi
Searched: Krueger (tokyo-fix-usdjpy-forward-test), 1kPips (four-techniques-one-survivor), SimpleMarkets (gotobi re-test), Krohn/Bank of Canada (fixings around the clock), Ito & Yamada NBER 22820, arxiv 2301.13204, prop-trading microstructure page. Result: 5 items. Blocked or empty sites: none new.

## 1 · STRATEGY · Tokyo-fix gotobi/month-end post-fix fade (short after 09:55 JST)
**Rules:** Short USDJPY/EURJPY at the 09:55 JST bar on settlement days only (calendar day 5/10/15/20/25/30, or last business day of the month); exit 30 min later (time exit), stop 20 pips. No long side. Timeframes M1/M5. Entry window 09:50-10:00 JST. Shifted gotobi (preceding business day when the date falls on a weekend) not encoded (no preceding-business-day mapping in engine) but are the strongest subset in practitioner samples.
**Source:** Krueger, "The Tokyo Fix at 09:55 ... forward test" (kruegeralgorithms.com, 2025-09-29); 1kPips, "Four Techniques Tested, One Survived" (1kpips.com, 2026-09-11); SimpleMarkets research log (simplemarkets.io, 2026-10-14).
**Evidence:** 1kPips, 2019-Sep 2026, 1,991 days: short 09:55 exit 25 min on gotobi+month-end (549 events) USDJPY +3.7 pips mean, t=7.4, 7/7 years positive; EURJPY +4.0 pips, t=8.2; spread at fix 0.3/0.4 pips. Krueger, 2015-2022 (holdout 2023-06/2026): gotobi rule +3.35 bp, t=3.0 (n 573); month-end rule +4.35 bp, t=4.9 (n 96, 8/8 years); real-tick spread median 0.3 pips on all day types. SimpleMarkets: pre-fix long gotobi PF 1.46 (2018-20) vs 0.51 on matched ordinary days. Costs: USDJPY round trip ~1.65 pips (spread 0.3 + commission 1.05 + slippage 0.3); edge ~2.2-2.6x RT, documented PF 1.36-2.23 net of costs in tick data.
**Critique:** Whole 2019-2026 window is the sample for 1kPips (no holdout); Krueger multiple-testing correction leaves gotobi at q=0.13 and month-end at q=0.15 (passed locally, not globally). Month-end rule rests on ~5 best months (holdout t 0.6 without them). Switch must occur within ~1 minute of the fix (1 min late cuts gotobi from +4.5 to +1.9 bp). Size is small: ~70 gotobi + ~12 month-end days/year, 3-5 bp/trade.
**Survives costs?** Narrowly: edge is only 2-3x the round trip and win rate ~55-61%, but tick-data tests (YuRa 9h-entry survivor PF 1.36 OOS; Krueger real ticks) show positive PF after 1.6-pip costs; the 30-min hold is short enough to avoid swap. Treat as a small building block, not a standalone system.
**Next step:** Backtest on our M1 USDJPY/EURJPY; verify the gotobi + month-end day filter and the 1-minute execution sensitivity; check whether shifted gotobi days (preceding business day) are even stronger.
**File:** strategies/tokyo_fix_gotobi_fade/v1.tsf.yaml

## 2 · NOT-TO-TRADE · Ordinary-day Tokyo fix drift (the daily fix is not an edge)
**Rules:** Do not trade the 09:55 Tokyo fix on ordinary (non-settlement) business days: the after-fix move is <0.5 pip on USDJPY (1kPips, 1,991 days), and the pre-fix long on all days that paid in 2010-17 (PF 1.40) died 2018-26 (PF 0.97, -4.4%); EURJPY/USDJPY ordinary-day PF 0.91-1.12 in 2018-26. Only settlement days (gotobi + month-end) carry the flow.
**Source:** SimpleMarkets research log (simplemarkets.io, 2026-10-14); 1kPips (1kpips.com, 2026-09-11).
**Evidence:** SimpleMarkets control C1 (same 03:00-09:55 JST window, all days): USDJPY PF 1.40 (2010-17, +2.6 pips/trade) vs PF 0.97 (2018-26, -0.5 pips); EURJPY 1.31 vs 1.12; AUDJPY 1.05 vs 0.91. Gotobi-only cells stayed positive (USDJPY PF 1.36 2018-26). 1kPips: ordinary-day after-fix move <0.5 pip vs 3.7 pips on settlement days.
**Critique:** The 2010-17 ordinary-day drift could be a regime that ended; even in-sample it was ~3x smaller than gotobi. Any "daily fix" rule is a superset that dilutes the edge.
**Survives costs?** No: ordinary days net below the round trip in every recent sample; the failed tokyo_fix_gotobi (every-weekday) variants (-0.02 to -0.04 R/trade) confirm it on our data.
**Next step:** None; keep the day filter strict.

## 3 · RULE · The Tokyo-fix V-shape is fix-specific, not clock-specific
**Rules:** On every Japanese business day, USD appreciates into the 09:55 JST fix and depreciates after it: +1.43 bp in the 30 min before (t=6.7) and -1.35 bp in the 30 min after (t=6.4), 2015-2022; the same pattern reverses on Japanese holidays with no fix (-4.28 bp in the 2h before, t=-2.9, n=112). Windows: 09:25-09:55 and 09:55-10:25 JST. Gotobi days are ~2x stronger (+2.74 bp over 2h pre-fix vs +0.23 other days).
**Source:** Krueger, "The Tokyo Fix at 09:55..." (kruegeralgorithms.com); Krohn, Mueller & Whelan, "Foreign Exchange Fixings and Returns Around the Clock" (Bank of Canada staff WP 2021-48, 1999-2019).
**Evidence:** Krueger: holidays test shows the effect belongs to the fix, not the clock. Krohn: JPY post-Tokyo reversal 7.94% annualised, the largest of the G9; robust 1999-2019, not day-of-week/month-of-year driven; ~2.5 bp per fix in both directions. Ito & Yamada (NBER 22820): persistent USD buy imbalances from importers, hump-shaped prices, spikes at 09:55, stronger on gotobi (5/10/15/20/25/30).
**Critique:** Krohn's post-Tokyo window is 09:55-15:00 JST (5 hours), so the daily drift is spread, not a 30-min trade; the sharp 30-min move is settlement-day concentrated. Krohn's reversal is annualised over ~252 days and includes non-settlement days.
**Survives costs?** As a filter/fact only: the per-fix drift (~2.5 bp) is below the ~1.65-pip round trip on USDJPY, so it is not directly tradeable; use it to time other decisions or to avoid fighting the fix.
**Next step:** Use as context/regime filter rather than entry.

## 4 · LEAD · Pre-fix long on gotobi (revisits failed tokyo_fix_runup_long)
**Rules:** Long USDJPY from ~9h before the fix (overnight) to 09:55 JST, gotobi days only, exit at the fix; skip if spread >3 pips; fixed SL 15-60 pips. Revisits the failed `tokyo_fix_runup_long` (archived 2026-10-16, 3Y -0.06 R/trade) with new evidence.
**Source:** YuRa Trading, "Gotobi Tokyo Fix" (yuratrading.com, 2022-2026); SimpleMarkets (simplemarkets.io, 2026-10-14); Krueger (kruegeralgorithms.com).
**Evidence:** YuRa: 9h-before-fix entry, SL 60, OOS 2022-2026 +$2,171 on $10k (283 trades, PF 1.36, WR 54.4%, DD 6.8%), 4/4 years positive; kept only 67% of in-sample PF (gate 70%) so rejected by its author, now on demo. 4h entry collapsed OOS (PF 0.79). SimpleMarkets: gotobi pre-fix long PF 1.46 (2018-20) vs 0.51 ordinary days. Krueger: gotobi rise +2.74 bp over 2h pre-fix vs +0.23 other days. YuRa note: long USDJPY swap is positive, so part of return is carry.
**Critique:** YuRa failed its own 70% PF-retention gate and consumed 6 OOS runs; the edge is lopsided (skipping a marginal edge costs nothing). Multiple-testing across 19 candidates leaves gotobi at q=0.13. Carry contributes ~25% of YuRa's net profit (swap zeroed: OOS +16.2% at PF 1.26).
**Survives costs?** Possibly but marginal and fragile: OOS PF 1.36 on 283 trades with real ticks; would need our own M1 test and a clean single OOS run before trusting.
**Next step:** If TradeLab wants to revisit the run-up-long line, test the 9h entry with our costs and a held-out period, reporting carry separately.

## 5 · RULE · Magnitudes and day types: gotobi vs month-end vs shifted days
**Rules:** Settlement-day strength ranking: month-end (and gotobi stacked on month-end) > shifted gotobi (preceding business day when the date falls on a weekend/holiday) > ordinary gotobi (5/10) > ordinary days. 1kPips: 20th/25th/month-end carry most; 5th/10th add ~1 pip. Practitioner 12-month sample (forex-scalping.com): ordinary days drifted 3 pips and faded 2; business-day gotobi 7/4; shifted days 10/6; month-end gotobi 12/8 (shifted group n=15, month-end n=10, treat as hints). Post-fix mean reversion: gotobi 4.5-12.0 pips vs non-gotobi 1.0-3.0 pips; EBS spread at 09:55: gotobi 2.2-4.8 pips vs non-gotobi 0.6-1.4 pips (whatisproptrading.com, unverified prop-desk figures). Gotobi days are ~70/year plus ~12 month-ends.
**Source:** 1kPips (1kpips.com); forex-scalping.com thread (2026-10-07); whatisproptrading.com (2026-10-07); Krueger.
**Evidence:** Krueger: gotobi rise +2.74 bp/2h vs +0.23 other days. SimpleMarkets: 5th/10th add less. All consistent: settlement-day flow scales with invoice concentration.
**Critique:** The prop-desk microstructure table (spread half-lives, decay) is unverified marketing-style content; treat as qualitative. Shifted/month-end sub-samples are tiny (n=10-15).
**Survives costs?** N/A (fact set); use to size expectations: only month-end/shifted gotobi are clearly above the round trip; ordinary gotobi are marginal.
**Next step:** Encode shifted gotobi in the engine if preceding-business-day mapping is added (high value).

## Good places for future searches
- https://kruegeralgorithms.com/en/research/tokyo-fix-usdjpy-forward-test — best single source for this topic: exact bp by day type, holiday control, real-tick costs, multiple-testing correction.
- https://1kpips.com/en/blog/four-techniques-one-survivor — clean 1,991-day test with gotobi vs ordinary split and year-by-year stability.
- https://simplemarkets.io/strategies/research-log/tokyo-fix-gotobi-effect — pre-fix long gotobi vs ordinary control (PF 1.46 vs 0.51) and post-fix fade null test.
- https://www.bankofcanada.ca/wp-content/uploads/2021/10/swp2021-48.pdf — Krohn et al. fixings around the clock; USD appreciated pre-fix on all days, JPY largest post-Tokyo reversal; robust 1999-2019.
- https://business.columbia.edu/sites/default/files-efs/imce-uploads/Research/Research_Papers/WP_352.Ito-Yamada.Tokyo_Fixing_Puzzles.pdf — Ito & Yamada tick-data fixing puzzles: importer imbalances, hump-shaped prices, pre-2008 bank bias.
- https://arxiv.org/html/2301.13204 — gotobi anomaly trading study (Bessho et al.).
- https://yuratrading.com/results/gotobi-tokyo-fix — tick-data gotobi backtest with OOS, useful as a NOT-TO-TRADE-ish marginal case.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `tokyo_fix_gotobi_fade` (strategy): Imported: `strategies/tokyo_fix_gotobi_fade/v1.tsf.yaml`, untested; the Lab tests it by itself
