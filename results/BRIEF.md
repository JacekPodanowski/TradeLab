# BRIEF 2026-09-30T17:37Z | window 13:37→17:37 | DEMO
STATUS  error | eq 999,713 (-0.02% 4h, -287 since start; base 1,000,000 demo) | open 13 pos, risk 0.12% (1,198) | kill-DD 0.0/20%
NEEDS_ACTION yes
WHY 1 4 errors in the window (BROKER_LOST, BROKER_ERROR) → HEALTH.md#errors
WHY 2 job done orb-target-nas100 → jobs/orb-target-nas100.md
Δ4h     trades 4 | R -3.56 | P/L -332 | W/L 0/4 | cost 0.02R/tr
BEST    -
WORST   donchian_trend@v1 BTCUSD@M30 -1.0 | donchian_trend@v1 XAUUSD@M30 -1.0 | donchian_trend@v1 XAUUSD@H1 -1.0
NEAR    -
TF      best M15 -0.5 | worst M30 -2.0
FLAGS   new - | open E-GAP:09-29 22:20
EVOLVER new - | promote - | retire - | refused 1 | searching ema_pullback@v1 (candidates)
JOBS    done orb-target-nas100 | waiting 0 | running formations | backfill cells done 6 | sweep variants tried 3
FORMS   confirmed - | needs data 1 | rejected 0 | untested 33 → formations/INDEX.md
HEALTH  gaps 1 | reconnects 3 | errors 4
DATA    last Trader row 09-30 17:33 | trades 13 | open 13
