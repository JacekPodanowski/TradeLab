# SINCE · 2026-10-15

What the Lab produced since the Manager's and the Inventor's last run, then the decisions left for each. Read this first, open a report only for a line that needs it (MANAGER.md 0, INVENTOR.md 0). Written by lab-sync; numbers are the analyzer's.

Research queue: all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed).

## Manager: since its last run (2026-10-14 23:17, 3ef70ff)
- backfill: 6 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - golden_master@v9 (new): 3Y +0.06R/tr ±0.15 on 152 · 5Y +0.03R/tr ±0.10 on 252 · 10Y -0.03R/tr ±0.08 on 471
  - crt_sweep_entry@v1 (new): 3Y running · 5Y running · 10Y running
  - keltner_d1_trend@v1 (new): 3Y +0.29R/tr ±0.25 on 131 · 5Y running · 10Y running
  - … 3 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - momentum12_exhaustion: rejected (no edge: excess +0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 42586)
  - crt_sweep_reversal: rejected (no edge: excess +0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.17R after costs on 136912)
- job answers: 2 new → results/jobs/<name>.md: bear-2022, gold-bear-2020-22
- drafts from the free agents → research/intake.jsonl: 7 imported
- nothing new: evolver searches, archived, version switches, strategies from formations

Decisions left for the Manager:
- survivors to check: bb_rsi_mean_reversion_h4@v1 (both tests answered); bb_rsi_mean_reversion_h4@v2 (both tests answered); envelope_reversion_index@v1 (both tests answered) … (48 in all) → results/BACKFILL.md, results/jobs/
- harvested drafts that survived (review against the item's Rules, MANAGER.md task 4): xauusd_h4_donchian, xauusd_h4_breakout_ema, golden_master, bb_rsi_mean_reversion_h4, ger40_h1_dual_ma_long_trend …
- 'looks broken' items: 5 → results/ARCHIVE.md: strategy apex_180d_breakout: v1: 31 trades over 10Y (under 100): untes; strategy concretum_donchian_trend: v1: 41 trades over 10Y (under 100):; strategy xagusd_h1_ema_cross: v1: 16 trades over 10Y (under 100): unte …
- archive rule lists 0 strategy family(ies), 2 formation(s) → `tradelab archive suggest`
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inventor: since its last run (2026-10-15 00:25, 9d018da)
- backfill: 6 version(s) new or moved → results/BACKFILL.md, the 10Y total first:
  - golden_master@v9 (new): 3Y +0.06R/tr ±0.15 on 152 · 5Y +0.03R/tr ±0.10 on 252 · 10Y -0.03R/tr ±0.08 on 471
  - crt_sweep_entry@v1 (new): 3Y running · 5Y running · 10Y running
  - keltner_d1_trend@v1 (new): 3Y +0.29R/tr ±0.25 on 131 · 5Y running · 10Y running
  - … 3 more
- formation verdicts: 2 new or moved → results/formations/INDEX.md:
  - momentum12_exhaustion: rejected (no edge: excess +0.01 R, 90% CI top +0.01 < 0.1; as a trade -0.17R after costs on 42586)
  - crt_sweep_reversal: rejected (no edge: excess +0.00 R, 90% CI top +0.00 < 0.1; as a trade -0.17R after costs on 136912)
- job answers: 2 new → results/jobs/<name>.md: bear-2022, gold-bear-2020-22
- drafts from the free agents → research/intake.jsonl: 4 imported
- nothing new: evolver searches, archived, version switches, strategies from formations

Decisions left for the Inventor:
- with the Inventor (7 days): apex_180d_breakout, btc_asian_sweep_reclaim, concretum_donchian_trend, ema200_adx_gold_cross, fx_ema_cross_daily_trend …
- formations inconclusive on all 10 years: fear_index_extreme_fear_rebound_wide, trend_crash_rebound_wide, disc_audusd_h1_252699_down06, disc_audusd_h4_252699_down01, disc_ger40_h1_252699_down06 …

## Inbox: 2 file(s) waiting → research/inbox/free/<name>.md
- explore-20261014-2323: testable 3 (1 strategy, 2 formation), files imported 3
- explore-20261015-0017: testable 4 (1 strategy, 3 formation), files imported 4
