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
- 2026-10-06 · **us_open_orb** · 3Y -0.13R/tr ±0.11 (1,103 tr), 5Y -0.14 ±0.08 (1,773); placebo p 0.73: no better than a random direction; index_orb's open edge doesn't transfer to gold, oil or bitcoin
- 2026-10-06 · **xtiusd_pit_orb** · 3Y -0.21R/tr ±0.16 (417 tr), 5Y -0.23 ±0.12 (721); placebo p 0.26; no trend or level filter helped (levels-trend-filters-others)
- 2026-10-06 · **sr_trend_bounce** · 3Y -0.21R/tr ±0.02 (13,472 tr), 5Y -0.21 ±0.01 (22,579); its formation sr_multi_touch_bounce: levels hold no more than random bars
- 2026-10-06 · **nas100_close_momentum** · 3Y -0.06R/tr ±0.04 (465 tr), 5Y -0.03 ±0.03 (802), 10Y -0.03 ±0.02 (1,488): the close's direction doesn't pay NAS100's costs
- 2026-10-06 · **double_bottom_measured** · 5Y -0.04R/tr ±0.03 on 2033, 10Y -0.05R/tr ±0.02 on 3737: both long periods below 0 (3Y -0.02 on 1200)
- 2026-10-06 · **london_breakout_au** · 5Y -0.09R/tr ±0.06 on 1057, 10Y -0.09R/tr ±0.04 on 2126: both long periods below 0 (3Y +0.00 on 566)
- 2026-10-06 · **nas100_quiet_drift** · 5Y -0.11R/tr ±0.10 on 138, 10Y -0.10R/tr ±0.05 on 464: both long periods below 0
- 2026-10-06 · **utbot_stc_h1** · 3Y -0.06R/tr ±0.05 on 2042 (10Y -0.06 ±0.03 on 6715): below 0 in every period
- 2026-10-06 · **xauusd_london_continuation** · 5Y -0.04R/tr ±0.03 on 2590, 10Y -0.15R/tr ±0.02 on 4787: both long periods below 0
- 2026-10-06 · **fx_ema_cross_daily_trend** · lost money in 2 periods: 1Y -0.2R on 106, 10Y -22.6R (-0.02R/tr ±0.07) on 981 (3Y +0.04, 5Y +0.04 ±0.11)
- 2026-10-06 · **macd_rsi_stoch_daily_breakout** · lost money in 3 periods: 3Y -0.06R/tr ±0.13 on 166, 5Y -0.04 ±0.09 on 276, 10Y -0.01 ±0.07 on 481
- 2026-10-06 · **xauusd_asia_drift** · lost money in 2 periods: 5Y -0.01R/tr ±0.05 on 1286, 10Y -0.06 ±0.04 on 2576 (beat its placebo, p 0.006, but doesn't pay over 10 years)
- 2026-10-06 · **fx_ema_cross_daily_trend** · restored
- 2026-10-06 · **xauusd_asia_drift** · restored
- 2026-10-06 · **nas100_orb_retrace** · no edge now: 3Y +0.003R/tr on 228; none overall: 10Y -74.7R (-0.11R/tr ±0.12) on 701; no better than its random-direction placebo
- 2026-10-06 · **nas100_overnight_drift** · no edge now: 3Y +0.017R/tr on 743 (under +0.02); none overall: 10Y -49.7R (-0.02R/tr ±0.01) on 2468
- 2026-10-09 · **d1_breakout_55_h4** · 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none overall
- 2026-10-09 · **supertrend_h1_siblings** · 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: none overall
- 2026-10-09 · **supertrend_h4_diversified** · 3Y -0.020R/tr on 779 (not above +0.02: no edge now), 10Y -71.7R (-0.03R/tr) on 2378: none overall
- 2026-10-09 · **us500_orb** · 3Y -0.107R/tr on 469 (not above +0.02: no edge now), 10Y -114.5R (-0.08R/tr) on 1504: none overall
- 2026-10-09 · **pwh_pwl_sweep_reversal_eurusd_wide_f** · 3Y +0.001R/tr on 490 (not above +0.02: no edge now), 10Y -60.0R (-0.03R/tr) on 1773: none overall
- 2026-10-09 · **ichimoku_intraday** · 3Y +0.001R/tr on 1961 (not above +0.02: no edge now), 10Y -258.9R (-0.04R/tr) on 6565: none overall
- 2026-10-09 · **xagusd_three_high_fade** · 3Y -0.31R/tr ±0.02 on 2519: loses now, the interval is below 0
