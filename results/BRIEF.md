# BRIEF 2026-10-02T23:45Z | window 19:45→23:45 | DEMO
STATUS  warn | eq 999,112 (-0.01% 4h, -888 since start; base 1,000,000 demo) | open 5 pos, risk 0.05% (468) | kill-DD 0.1/20%
NEEDS_ACTION yes
WHY 1 1 errors in the window (BROKER_LOST) → HEALTH.md#errors
Δ4h     trades 8 | R +0.22 | P/L +45 | W/L 4/4 | cost 0.03R/tr
BEST    squeeze_breakout@v1 XAUUSD@M30 +0.4 | supertrend_adx@v1 XTIUSD@M15 +0.4 | intraday_momentum@v1 NAS100@M30 +0.2
WORST   rsi2_reversion@v1 GBPUSD@M15 -0.3 | donchian_trend@v1 XTIUSD@M30 -0.3 | ema_pullback@v1 NAS100@M30 -0.2
NEAR    -
TF      best M30 +0.3 | worst H1 -0.1
FLAGS   new - | open W-SLIP:NAS100
EVOLVER new - | promote - | retire - | refused 7 | idle
JOBS    done - | waiting 0 | running - | backfill cells done 0 | sweep variants tried 3
FORMS   confirmed - | needs data 15 | rejected 26 | untested 0 → formations/INDEX.md
EVIDENCE eta 3 | finding α 0.1 | forward good 0 bad 0 | last move -
HEALTH  gaps 5 | reconnects 1 | errors 1
DATA    last Trader row 10-02 23:27 | trades 70 | open 5
