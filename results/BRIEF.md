# BRIEF 2026-11-05T07:45Z | window 03:45→07:45 | DEMO
STATUS  warn | eq 996,437 (0.00% 4h, -3,563 since start; base 1,000,000 demo) | open 14 pos, risk 0.12% (1,209) | kill-DD 0.5/20%
NEEDS_ACTION yes
WHY 1 2 errors in the window (TRACK_ERROR) → HEALTH.md#errors
WHY 2 job refused auto-news-btc_peak_hours_21utc-v1: btc_peak_hours_21utc@v1: no file strategies/btc_peak_hours_21utc/v1.tsf.yaml → jobs/auto-news-btc_peak_hours_21utc-v1.md
WHY 3 job refused auto-news-index_overnight_tuesday_nas100-v1: index_overnight_tuesday_nas100@v1: no file strategies/index_overnight_tuesday_na → jobs/auto-news-index_overnight_tuesday_nas100-v1.md
WHY 4 job refused auto-placebo-btc_peak_hours_21utc-v1: btc_peak_hours_21utc@v1: no file strategies/btc_peak_hours_21utc/v1.tsf.yaml → jobs/auto-placebo-btc_peak_hours_21utc-v1.md
WHY 5 job refused auto-placebo-index_overnight_tuesday_nas100-v1: index_overnight_tuesday_nas100@v1: no file strategies/index_overnight_tuesday_na → jobs/auto-placebo-index_overnight_tuesday_nas100-v1.md
WHY 6 job refused auto-regime-btc_peak_hours_21utc-v1: btc_peak_hours_21utc@v1: no file strategies/btc_peak_hours_21utc/v1.tsf.yaml → jobs/auto-regime-btc_peak_hours_21utc-v1.md
WHY 7 job refused auto-regime-index_overnight_tuesday_nas100-v1: index_overnight_tuesday_nas100@v1: no file strategies/index_overnight_tuesday_na → jobs/auto-regime-index_overnight_tuesday_nas100-v1.md
WHY 8 job refused auto-stress-btc_peak_hours_21utc-v1: btc_peak_hours_21utc@v1: no file strategies/btc_peak_hours_21utc/v1.tsf.yaml → jobs/auto-stress-btc_peak_hours_21utc-v1.md
WHY 9 job refused auto-stress-index_overnight_tuesday_nas100-v1: index_overnight_tuesday_nas100@v1: no file strategies/index_overnight_tuesday_na → jobs/auto-stress-index_overnight_tuesday_nas100-v1.md
Δ4h     trades 0 | R 0.00 | P/L +0 | W/L 0/0 | cost -
BEST    -
WORST   -
NEAR    -
TF      -
FLAGS   new - | open W-LOWN:ger40_h1_dual_ma_long_trend@v7, W-LOWN:index_orb@v1, W-LOWN:index_orb@v2, W-LOWN:index_orb@v3, W-LOWN:index_orb@v4, W-LOWN:index_orb@v5 (+26 more → SUMMARY.md#flags)
EVOLVER new - | promote - | retire - | refused 1 | idle
JOBS    done - | refused auto-news-btc_peak_hours_21utc-v1, auto-news-index_overnight_tuesday_nas100-v1, auto-placebo-btc_peak_hours_21utc-v1 | waiting 0 | running - | backfill cells done 327 | sweep variants tried 615
FORMS   confirmed - | needs data 5 | rejected 0 | untested 0 → formations/INDEX.md
EVIDENCE eta 4 (tuned) | finding α 0.1 | forward good 0 bad 0 | last move 10-09 eta 3→4.0 (tighten: yield 0% < 10%)
HEALTH  gaps 3 | reconnects 0 | errors 2
DATA    last Trader row 11-05 07:26 | trades 230 | open 14
