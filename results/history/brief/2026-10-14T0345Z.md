# BRIEF 2026-10-14T03:45Z | window 23:45→03:45 | DEMO
STATUS  warn | eq 998,648 (0.00% 4h, -1,352 since start; base 1,000,000 demo) | open 0 pos, risk 0.00% (0) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 2 errors in the window (BROKER_LOST) → HEALTH.md#errors
WHY 2 job done auto-placebo-envelope_reversion_index-v1 → jobs/auto-placebo-envelope_reversion_index-v1.md
WHY 3 job done auto-placebo-gold_h4_donchian_2r-v1 → jobs/auto-placebo-gold_h4_donchian_2r-v1.md
WHY 4 job done auto-placebo-golden_master-v7 → jobs/auto-placebo-golden_master-v7.md
WHY 5 job done auto-placebo-keltner_breakout-v5 → jobs/auto-placebo-keltner_breakout-v5.md
WHY 6 job done auto-placebo-keltner_breakout-v6 → jobs/auto-placebo-keltner_breakout-v6.md
WHY 7 job done auto-placebo-stoch_daily_breakout_xauusd_h1-v1 → jobs/auto-placebo-stoch_daily_breakout_xauusd_h1-v1.md
WHY 8 job done auto-placebo-supertrend_ema200_trend-v8 → jobs/auto-placebo-supertrend_ema200_trend-v8.md
WHY 9 job done auto-stress-envelope_reversion_index-v1 → jobs/auto-stress-envelope_reversion_index-v1.md
WHY 10 job done auto-stress-gold_h4_donchian_2r-v1 → jobs/auto-stress-gold_h4_donchian_2r-v1.md
WHY 11 job done auto-stress-golden_master-v7 → jobs/auto-stress-golden_master-v7.md
WHY 12 job done auto-stress-keltner_breakout-v5 → jobs/auto-stress-keltner_breakout-v5.md
WHY 13 job done auto-stress-keltner_breakout-v6 → jobs/auto-stress-keltner_breakout-v6.md
WHY 14 job done auto-stress-stoch_daily_breakout_xauusd_h1-v1 → jobs/auto-stress-stoch_daily_breakout_xauusd_h1-v1.md
WHY 15 job done auto-stress-supertrend_ema200_trend-v8 → jobs/auto-stress-supertrend_ema200_trend-v8.md
WHY 16 job done golden-master-v4-target-high → jobs/golden-master-v4-target-high.md
WHY 17 job done golden-master-v4-timeframes → jobs/golden-master-v4-timeframes.md
WHY 18 job done index-orb-v2-range-sweep → jobs/index-orb-v2-range-sweep.md
WHY 19 job done index-orb-v2-target-sweep → jobs/index-orb-v2-target-sweep.md
WHY 20 job done keltner-v4-len-sweep → jobs/keltner-v4-len-sweep.md
WHY 21 job done keltner-v4-m30 → jobs/keltner-v4-m30.md
WHY 22 job done keltner-v4-trend-filters → jobs/keltner-v4-trend-filters.md
WHY 23 job done supertrend-v7-len-sweep → jobs/supertrend-v7-len-sweep.md
WHY 24 job done supertrend-v7-mult-sweep → jobs/supertrend-v7-mult-sweep.md
WHY 25 job refused ger40-dual-ma-v6-stop-sweep: params: sl_points = 51, 67, 83, 99 is outside its evolution.tune range {'role':  → jobs/ger40-dual-ma-v6-stop-sweep.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1, W-LOWN:pdh_pdl_sweep@v1
EVOLVER new - | promote - | retire - | refused 7 | idle
JOBS    done auto-placebo-envelope_reversion_index-v1, auto-placebo-gold_h4_donchian_2r-v1, auto-placebo-golden_master-v7 | refused ger40-dual-ma-v6-stop-sweep | waiting 0 | running - | backfill cells done 222 | sweep variants tried 74
FORMS   confirmed - | needs data 11 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 0 | reconnects 2 | errors 2
DATA    last Trader row 10-14 03:28 | trades 86 | open 0
