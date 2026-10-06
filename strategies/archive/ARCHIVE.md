# Archive

What stopped being tested or used, and why (src/tradelab/archive.py; `tradelab archive restore` brings it back).

- 2026-10-03 · **donchian_trend** · 3Y -0.05R/tr ±0.04 on 4683 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **ema_pullback** · 3Y -0.10R/tr ±0.02 on 9612 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **intraday_momentum** · 3Y -0.08R/tr ±0.04 on 1599 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **london_breakout** · 3Y -0.11R/tr ±0.05 on 1647 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **pdh_pdl_sweep** · 3Y -0.14R/tr ±0.04 on 3219 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **rsi2_reversion** · 3Y -0.06R/tr ±0.01 on 9811 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **squeeze_breakout** · 3Y -0.08R/tr ±0.04 on 2999 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **supertrend_adx** · 3Y -0.06R/tr ±0.02 on 5185 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-03 · **vwap_reversion** · 3Y -0.06R/tr ±0.03 on 2345 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02)
- 2026-10-06 · **btc_night_drift** · 3Y -0.02R/tr, 90% CI [-0.052, +0.009] on 734 trades, 1Y -0.03R on 260 (results/data/backtests.csv): no edge after costs; a 1h45m hold pays BTC's ~30-dollar spread and slippage each way, which the published gross effect (Padysak & Vojtko) never covered; stuck in the backfill (5Y/10Y skipped, the 3Y interval touches 0), archived by hand (PLAN improvement 5)
- 2026-10-06 · **fx_post_fix_drift** · 3Y -0.03R/tr ±0.03 on 1,536 trades (EURUSD -0.034 [-0.074,+0.006], GBPUSD -0.019 [-0.058,+0.020]), 1Y -0.06R ±0.05 on 515: no edge after costs on either pair; stuck in the backfill (5Y/10Y skipped, the 3Y interval touches 0), archived by hand (PLAN improvement 5)
