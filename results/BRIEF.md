# BRIEF 2026-10-18T03:45Z | window 23:45→03:45 | DEMO
STATUS  warn | eq 999,685 (-0.01% 4h, -315 since start; base 1,000,000 demo) | open 3 pos, risk 0.02% (224) | kill-DD 0.0/20%
NEEDS_ACTION yes
WHY 1 25 errors in the window (BROKER_LOST, TRACK_ERROR) → HEALTH.md#errors
WHY 2 job done auto-placebo-nas100_macd_session-v3 → jobs/auto-placebo-nas100_macd_session-v3.md
WHY 3 job done auto-placebo-supertrend_ema200_trend-v14 → jobs/auto-placebo-supertrend_ema200_trend-v14.md
WHY 4 job done auto-placebo-xauusd_h4_breakout_ema-v3 → jobs/auto-placebo-xauusd_h4_breakout_ema-v3.md
WHY 5 job done auto-regime-nas100_macd_session-v3 → jobs/auto-regime-nas100_macd_session-v3.md
WHY 6 job done auto-regime-xauusd_h4_breakout_ema-v3 → jobs/auto-regime-xauusd_h4_breakout_ema-v3.md
WHY 7 job done auto-stress-nas100_macd_session-v3 → jobs/auto-stress-nas100_macd_session-v3.md
WHY 8 job done auto-stress-supertrend_ema200_trend-v14 → jobs/auto-stress-supertrend_ema200_trend-v14.md
WHY 9 job done auto-stress-xauusd_h4_breakout_ema-v3 → jobs/auto-stress-xauusd_h4_breakout_ema-v3.md
WHY 10 job done index-orb-year-strength → jobs/index-orb-year-strength.md
WHY 11 job done supertrend-v12-sides → jobs/supertrend-v12-sides.md
WHY 12 job done trend-volk-fine → jobs/trend-volk-fine.md
WHY 13 job done trend-volk-wide → jobs/trend-volk-wide.md
WHY 14 job refused execution-ger40-dual-ma-v6: job: must be one of backtest | sweep | filter | placebo | metalabel, not 'execut → jobs/execution-ger40-dual-ma-v6.md
WHY 15 job refused execution-index-orb-v2: job: must be one of backtest | sweep | filter | placebo | metalabel, not 'execut → jobs/execution-index-orb-v2.md
WHY 16 job refused execution-keltner-v6: job: must be one of backtest | sweep | filter | placebo | metalabel, not 'execut → jobs/execution-keltner-v6.md
WHY 17 job refused execution-supertrend-v9: job: must be one of backtest | sweep | filter | placebo | metalabel, not 'execut → jobs/execution-supertrend-v9.md
WHY 18 job refused execution-tokyo-fix-v1: job: must be one of backtest | sweep | filter | placebo | metalabel, not 'execut → jobs/execution-tokyo-fix-v1.md
Δ4h     trades 1 | R -0.31 | P/L -18 | W/L 0/1 | cost -0.02R/tr
BEST    -
WORST   supertrend_ema200_trend@v9 BTCUSD@H1 -0.3
NEAR    -
TF      best H1 -0.3 | worst H1 -0.3
FLAGS   new - | open W-SLIP:NAS100, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:intraday_momentum@v1, W-LOWN:london_breakout@v1, W-LOWN:london_breakout_au@v1
EVOLVER new - | promote - | retire - | refused 3 | idle
JOBS    done auto-placebo-nas100_macd_session-v3, auto-placebo-supertrend_ema200_trend-v14, auto-placebo-xauusd_h4_breakout_ema-v3 | refused execution-ger40-dual-ma-v6, execution-index-orb-v2, execution-keltner-v6 | waiting 0 | running - | backfill cells done 68 | sweep variants tried 341
FORMS   confirmed - | needs data 15 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 19 | errors 25
DATA    last Trader row 10-18 03:27 | trades 96 | open 3
