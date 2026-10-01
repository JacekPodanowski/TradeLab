# BRIEF 2026-10-01T15:45Z | window 11:45→15:45 | DEMO
STATUS  error | eq 998,533 (-0.02% 4h, -1,467 since start; base 1,000,000 demo) | open 2 pos, risk 0.02% (214) | kill-DD 0.2/20%
NEEDS_ACTION yes
WHY 1 5 errors in the window (LOOP_ERROR) → HEALTH.md#errors
Δ4h     trades 11 | R -2.40 | P/L -201 | W/L 4/7 | cost 0.03R/tr
BEST    ema_pullback@v1 EURUSD@M30 +1.8 | ema_pullback@v1 EURUSD@M15 +1.8 | rsi2_reversion@v1 GBPUSD@M15 +0.4
WORST   rsi2_reversion@v1 USDJPY@M30 -1.0 | rsi2_reversion@v1 USDJPY@H1 -1.0 | pdh_pdl_sweep@v1 GBPUSD@M15 -1.0
NEAR    -
TF      best M30 +0.8 | worst M15 -2.2
FLAGS   new - | open E-GAP:09-30 23:05
EVOLVER new - | promote - | retire - | refused 4 | searching donchian_trend@v1 (candidates)
JOBS    done - | waiting 0 | running evolver | backfill cells done 172 | sweep variants tried 3
FORMS   confirmed - | needs data 14 | rejected 19 | untested 1 → formations/INDEX.md
EVIDENCE eta 3 | finding α 0.1 | forward good 0 bad 0 | last move -
INVERT  formation nas100_opex_pin (excess -0.99 ATR) | formation btc_weekend_monday_fade (excess -0.26 ATR) | +4; formations: the Formationer tests the inverse on its next pass
HEALTH  gaps 0 | reconnects 0 | errors 5
DATA    last Trader row 10-01 15:26 | trades 43 | open 2
