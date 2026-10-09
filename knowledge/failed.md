# Failed: what we tested and doesn't work

One short line each: what was claimed, what tested it, what came out. Kept so nobody adds it again; the Manager
adds a line whenever a test fails (knowledge/README.md). The full files are in `formations/archive/` and
`strategies/archive/` (`tradelab archive restore` brings one back if new evidence appears).

## Rules from the compendium
- **K-algo-007 · Volatility-targeting funds cut equity exposure after volatility spikes** · tested by formation atr_spike_mean_reversion → rejected · atr_spike_mean_reversion: no edge: excess -0.29 ATR, 90% CI top +0.03 < 0.1
- **K-crypto-001 · Bitcoin is thinnest and quietest at weekends** · tested by formation btc_weekend_monday_fade → rejected · btc_weekend_monday_fade: no edge: excess -0.26 ATR, 90% CI top -0.06 < 0.1
- **K-gold-002 · Round $100 levels slow gold down** · tested by formation round_number_reaction_gold → rejected · round_number_reaction_gold: no edge: excess +0.01 ATR, 90% CI top +0.06 < 0.1 · outside studies agree (2026-10-06): Tech Kick (2026, XAUUSD M5, 35,002 approaches) round $10-$100 levels reject 56.6% vs 56.1% at control levels
- **K-liquidity-001 · Round numbers hold until broken, then accelerate** · tested by formation round_number_stop_run_fx, round_number_reaction_gold → rejected · round_number_stop_run_fx: no edge: excess +0.00 ATR, 90% CI top +0.03 < 0.1; round_number_reaction_gold: no edge: excess +0.01 ATR, 90% CI top +0.06 < 0.1 · outside study agrees (2026-10-06): Krüger (2026, 15 markets, 9,474 round-level touches) round levels bounce 43.8% vs 47.5% at placebo levels (they break more often), the fade -2.8 bps net
- **K-sessions-001 · London and the London-New York overlap carry the FX day** · tested by formation asian_range_london_breakout → rejected · asian_range_london_breakout: no edge: excess -0.12 ATR, 90% CI top -0.02 < 0.1
- **K-trends-002 · The first half hour predicts the last half hour** · tested by formation nas100_last_half_hour_momentum → rejected · nas100_last_half_hour_momentum: no edge: excess -0.05 ATR, 90% CI top +0.00 < 0.1
- **K-volatility-003 · Compression comes before expansion, not before a direction** · tested by formation nr7_breakout, bb_keltner_squeeze_release → rejected · nr7_breakout: moves the other way: excess -0.02 ATR (q 0.001); the inverse nr7_breakout_inverse: rejected; bb_keltner_squeeze_release: no edge: excess +0.01 ATR, 90% CI top +0.04 < 0.1
- **K-algo-002 · The London 4 pm WM/R fix: pressure before, reversal after, strongest at month end** · tested by formation london_fix_reversal, month_end_fix_reversal → rejected / flat · london_fix_reversal: no edge, excess +0.03 ATR, 90% CI top +0.08; month_end_fix_reversal: excess -0.05 ATR on 352 events, 90% CI [-0.21, +0.11] (archived 2026-10-06)
- **K-fx-001 · USDJPY rises into the 9:55 Tokyo fix and falls back after it** · tested by formation usdjpy_gotobi_prefix_rise, usdjpy_tokyo_fix_reversal → rejected / flat · gotobi rise: +0.60 ATR (q 0.005) doesn't pay, -0.50R after costs; fix reversal: excess +0.01 ATR on 1,063 days, 90% CI [-0.13, +0.15] (archived 2026-10-06)
- **K-gold-001 · The London PM fixing moves gold in its first minutes** · tested by formation gold_pm_auction_move → flat · excess +0.03 ATR on 1,072 days, 90% CI [-0.08, +0.14], halves disagree (archived 2026-10-06)
- **K-trends-007 · A break of structure in the higher timeframe's trend continues** · tested by formation structure_bos_with_daily_trend → rejected · 9,602 events, excess -0.01 R [-0.03,+0.02]; as a trade -0.13R after costs (2026-10-06)
- **K-energy-001 · The Wednesday EIA report is a scheduled oil shock** · tested by formations xtiusd_eia_reaction_continuation, xtiusd_eia_day_last_half_hour → rejected · the reaction doesn't continue (-0.01 R, as a trade -0.24R); the afternoon after the report: no edge either way once the study settles bars on M1 (study 4: -0.06 R / inverse -0.00 R; study 3's 'q 0.000 reversal' was the tie artefact) (2026-10-06)
- **K-liquidity-002 · The previous day's high and low attract stops like round numbers** · tested by formation pdh_pdl_break_continuation (and its inverse) → rejected · 15,641 events, excess -0.02 R; the fade -0.21R after costs: neither direction pays (2026-10-06)
- **K-liquidity-004 · A level touched more often holds more often; an old one less** · tested by formation sr_multi_touch_bounce, strategy sr_trend_bounce → rejected / archived · 75,234 events, excess +0.00 R [-0.01,+0.01]; the strategy 5Y -0.21R/tr ±0.01 on 22,579 trades (2026-10-06)
- **K-liquidity-005 · Camarilla pivot levels: H3 / L3 turn price, H4 / L4 breaks run** · tested by formations camarilla_h3_l3_fade, camarilla_h4_l4_breakout → rejected · 42,863 and ~10k events, excess -0.00 / -0.01 R; as trades -0.24R and -0.22R after costs (free inbox 2026-10-06, tested the same day) (2026-10-06)
- **K-algo-001 · Execution algorithms trade the open and the close hardest** · tested by strategies us_open_orb, xtiusd_pit_orb → archived · 5Y -0.14R/tr ±0.08 and -0.23 ±0.12; both no better than a random direction (placebo p 0.73, 0.26): the open's volatility is real, a direction from it isn't, except NAS100 (index_orb) (2026-10-06)
- **K-algo-003 · Closing auctions and leveraged ETFs push in the direction of the day into the close** · tested by strategy nas100_close_momentum → archived · 3Y -0.06R/tr ±0.04, 10Y -0.03 ±0.02 on 1,488 trades (2026-10-06)
- **K-algo-004 · Dealer gamma hedging drives the last half hour of index futures** · tested by formation nas100_opex_pin (and its inverse) → archived · 143 events in 10 years, excess -0.12 R; inverse as a trade +0.05R [-0.14,+0.23]: too few events to ever decide (2026-10-06)
- **K-algo-005 · Triggered stops cascade: breaks through stop clusters run further than normal moves** · tested by formation pdh_pdl_break_continuation → rejected · breaks of yesterday's high/low run no further than random bars (excess -0.02 R on 15,641) (2026-10-06)

- **K-indices-004 · A quiet rise outside the home session keeps drifting** (the JPN225 Quiet Drift EA) · tested by strategy nas100_quiet_drift → archived · 5Y -0.11R/tr ±0.10 on 138, 10Y -0.10R/tr ±0.05 on 464: the Nikkei EA's edge doesn't carry to NAS100 after costs (2026-10-06)
- **K-gold-004 · Gold's London session continues the move since the previous London close** (tsmom-backtest) · tested by strategy xauusd_london_continuation → archived · 5Y -0.04R/tr ±0.03 on 2,590, 10Y -0.15R/tr ±0.02 on 4,787: the repo's +27% came from fills at the signal bar's close (2026-10-06)
- **K-indices-001 · Trend profits come overnight, reversal profits intraday** (Lou, Polk & Skouras 2019) · tested by strategy nas100_overnight_drift → archived · 3Y +0.017R/tr on 743 (under the +0.02 working bar), 10Y -0.02R/tr ±0.01 on 2,468: the overnight drift doesn't pay on NAS100 after costs (2026-10-06)
## Formations
- **A failed NY opening-range breakout reverses (turtle soup, NAS100)** · formation turtle_soup_orb_fail_nas100 → archived: flat, excess +0.00 ATR on 3,110 events, 90% CI [-0.10,+0.10], q 0.99 (2026-10-06)
- **USDJPY rises into the 9:55 Tokyo fix, then gives it back** · formation usdjpy_tokyo_fix_reversal → archived: flat, excess +0.01 ATR on 1,063 days, q 0.97 (2026-10-06)
- **Gold's LBMA PM auction: the first move continues** · formation gold_pm_auction_move → archived: flat, excess +0.03 ATR on 1,072 days, q 0.87, halves disagree (2026-10-06)
- **Month-end London 4 pm fix reverses the pre-fix move** · formation month_end_fix_reversal → archived: flat, excess -0.05 ATR on 118 month-ends, q 0.86 (2026-10-06)
- **The first 15 minutes after NFP set the direction (continuation)** · formation nfp_first15_continuation → rejected: no edge: excess -0.00 ATR on 192 events, 90% CI top +0.09 < 0.1; only the volatility shows (28% vs 18% reach 0.5 ATR) (2026-10-05)
- **WTI rises into Friday's settlement** · formation xtiusd_friday_afternoon_long → rejected: no edge: excess +0.02 ATR on 439 Fridays, 90% CI top +0.04 < 0.1; 2nd half -0.02 (2026-10-05)
- **Breakout of the previous day's high/low, retest holds** · formation breakout_retest_pd_level → rejected: no edge: excess -0.01 ATR, 90% CI top +0.06 < 0.1 (2026-10-03)
- **Flag after an impulse (continuation)** · formation bull_bear_flag → rejected: no edge: excess +0.02 ATR, 90% CI top +0.07 < 0.1 (2026-10-03)
- **20-bar Donchian breakout continuation (Turtle-style)** · formation donchian20_breakout_continuation → rejected: no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1 (2026-10-03)
- **Engulfing bar at a 20-bar extreme** · formation engulfing_at_extreme → rejected: no edge: excess -0.04 ATR, 90% CI top -0.01 < 0.1 (2026-10-03)
- **Inside-bar breakout** · formation inside_bar_breakout → rejected (its inverse too): moves the other way: excess -0.03 ATR (q 0.001); the inverse inside_bar_breakout_inverse: rejected (2026-10-03)
- **Key reversal bar on H4** · formation key_reversal_bar → rejected: no edge: excess +0.01 ATR, 90% CI top +0.10 < 0.1 (2026-10-03)
- **London 4 pm WM/R fix, reversal of the pre-fix move** · formation london_fix_reversal → rejected: no edge: excess +0.03 ATR, 90% CI top +0.08 < 0.1 (2026-10-03)
- **NY opening-range breakout (5/15/30 min)** · formation nas100_orb_breakout → rejected: edge +0.44 ATR (q 0.075) doesn't pay: -0.14R after costs (2026-10-03)
- **Previous-day high/low sweep and reversal** · formation pdh_sweep_reversal → rejected: no edge: excess +0.03 ATR, 90% CI top +0.09 < 0.1 (2026-10-03)
- **Pin bar (hammer / shooting star) at a 20-bar extreme** · formation pin_bar_rejection → rejected: no edge: excess -0.02 ATR, 90% CI top +0.01 < 0.1 (2026-10-03)
- **RSI(2) pullback in an established trend (Connors)** · formation rsi2_oversold_uptrend → rejected: no edge: excess +0.02 ATR, 90% CI top +0.06 < 0.1 (2026-10-03)
- **USDJPY rises into the 9:55 Tokyo fix on gotobi days** · formation usdjpy_gotobi_prefix_rise → rejected: edge +0.60 ATR (q 0.005) doesn't pay: -0.50R after costs; with a 2.76-ATR stop -0.19R (2026-10-03)
- **Intraday VWAP reclaim (loss) and continuation** · formation vwap_reclaim_continuation → rejected: no edge: excess +0.02 ATR, 90% CI top +0.04 < 0.1 (2026-10-03)
- **Wide-range bar follow-through** · formation wide_range_bar_followthrough → rejected: edge +0.02 ATR (q 0.094) doesn't pay: -0.20R after costs (2026-10-03)
- **XTIUSD first half hour predicts the last half hour** · formation xtiusd_last_half_hour_momentum → rejected: no edge: excess -0.02 ATR, 90% CI top -0.00 < 0.1 (2026-10-03)
- **New York sweeps the London range, then reverts to its other end** (LiquiditySweep repo) · formation ny_sweep_london_range_reversal → rejected: no edge: 4,931 events, excess -0.02 ATR, 90% CI top +0.07 < 0.1 (2026-10-06)
- **Camarilla H3/L3 fade** · formation camarilla_h3_l3_fade → archived: 42,863 events, excess -0.00 R; -0.24R after costs on 64,275 (2026-10-06)
- **Camarilla H4/L4 breakout** · formation camarilla_h4_l4_breakout → archived: excess -0.01 R; -0.22R after costs on 14,379 (2026-10-06)
- **Asian range Judas swing** · formation asian_range_judas_swing → archived: 9,447 events, excess -0.01 R; -0.30R after costs (2026-10-06)
- **Bitcoin overnight 10-day high** · formation btc_overnight_10d_high → archived: 266 events, excess -0.00 R; -0.09R after costs (2026-10-06)
- **FX weekend gap fill** · formation fx_weekend_gap_fill → archived: 321 events, excess +0.02 R, CI top +0.06 < 0.1; -0.00R after costs (2026-10-06)
- **NAS100 long after a down week** · formation nas100_down_week_long → archived: 209 events, excess -0.07 R; -0.09R after costs (2026-10-06)
- **NAS100 long after three down days** · formation nas100_three_down_days → archived: 112 events, excess -0.08 R; -0.07R after costs (2026-10-06)
- **NAS100 opening gap fills** · formation nas100_opening_gap_fill → archived: 1,276 events, excess +0.06 R (q 0.39); -0.23R after costs, CI top -0.17 (2026-10-06)
- **NAS100 option-expiry pin (and its inverse)** · formation nas100_opex_pin → archived: 143 events in 10 years, too few to decide (2026-10-06)
- **Previous-week high/low sweep reversal** · formation pwh_pwl_sweep_reversal → archived: 2,446 events, excess +0.02 R; -0.10R after costs (2026-10-06)
- **Gold London session continuation (formation)** · formation xauusd_london_session_continuation → archived: 2,580 events, excess -0.04 R; -0.24R after costs (2026-10-06)
- **Oil's EIA reaction continues** · formation xtiusd_eia_reaction_continuation → archived: 372 events, excess -0.01 R; -0.24R after costs (2026-10-06)

- **A double bottom / top with a neckline break moves on** · formation double_bottom_top → archived: the move is real (+0.07 R over random bars, q 0.003, 4,273 events) but it doesn't pay: -0.06R a trade after costs, and strategy double_bottom_measured (a measured target, a stop beyond the pattern) lost too: 5Y -0.04R/tr ±0.03 on 2,033, 10Y -0.05R/tr ±0.02 on 3,737 (2026-10-06)
- **Level lifecycle formations (Inventor, 2026-10-06)** · level_compression_break, level_failed_break_trap, level_magnet_approach → archived: no edge (excess -0.01 / +0.01 / +0.00 R on 6,771 / 6,187 / 14,428 events, CI tops ≤ +0.04); as trades -0.12 / -0.11 / -0.10R after costs (2026-10-06)
- **Bitcoin's 4-week trend continues for two more weeks (widened)** · formation btc_20d_momentum_wide → archived: rejected; 855 events; excess +0.01 R; as a trade -0.17R after costs on 1,220 (2026-10-09)
- **An H4 close beyond a daily level touched three times, in the daily trend, runs (widened)** · formation d1_level_break_h4_wide → archived: rejected; 1,680 events; excess +0.04 R; as a trade -0.11R after costs on 2,997 (2026-10-09)
- **NAS100 turn of the month (last trading day to the third of the next month) (widened)** · formation nas100_turn_of_month_wide → archived: rejected; 1,541 events; excess +0.05 R; as a trade -0.01R after costs on 1,558 (2026-10-09)
- **XAUUSD continues the US session's direction through the Asian session** · formation xauusd_us_to_asia_continuation → archived: rejected; 4,759 events; excess +0.00 R; as a trade -0.06R after costs on 4,757 (2026-10-09)
- **Liquidity sweep then break of structure (ICT-style) (widened)** · formation liquidity_sweep_bos_wide → archived: rejected; 324 events; excess -0.01 R; as a trade -0.27R after costs on 317 (2026-10-09)
## Strategies
- **donchian_trend** · strategy → 3Y -0.05R/tr ±0.04 on 4683 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **ema_pullback** · strategy → 3Y -0.10R/tr ±0.02 on 9612 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **intraday_momentum** · strategy → 3Y -0.08R/tr ±0.04 on 1599 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **london_breakout** · strategy → 3Y -0.11R/tr ±0.05 on 1647 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **pdh_pdl_sweep** · strategy → 3Y -0.14R/tr ±0.04 on 3219 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **rsi2_reversion** · strategy → 3Y -0.06R/tr ±0.01 on 9811 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **squeeze_breakout** · strategy → 3Y -0.08R/tr ±0.04 on 2999 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **supertrend_adx** · strategy → 3Y -0.06R/tr ±0.02 on 5185 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **vwap_reversion** · strategy → 3Y -0.06R/tr ±0.03 on 2345 trades: the 90% interval is below 0 (results/BACKFILL.md, 2026-10-02) (archived 2026-10-03)
- **Bitcoin drifts up 22:00-24:00 UTC** (Padysak & Vojtko) · strategy btc_night_drift → 3Y -0.02R/tr, 90% CI [-0.05, +0.01] on 734 trades: the gross effect doesn't pay BTC's spread and slippage on a 1h45m hold (archived 2026-10-06)
- **FX drifts after the 16:00 London fix** · strategy fx_post_fix_drift → 3Y -0.03R/tr ±0.03 on 1,536 trades (EURUSD, GBPUSD): no edge after costs (archived 2026-10-06)
- **us_open_orb** (index_orb on gold, oil, bitcoin) · strategy → 5Y -0.14R/tr ±0.08 on 1,773; placebo p 0.73 (archived 2026-10-06)
- **xtiusd_pit_orb** · strategy → 5Y -0.23R/tr ±0.12 on 721; placebo p 0.26 (archived 2026-10-06)
- **sr_trend_bounce** · strategy → 5Y -0.21R/tr ±0.01 on 22,579 (archived 2026-10-06)
- **nas100_close_momentum** · strategy → 10Y -0.03R/tr ±0.02 on 1,488 (archived 2026-10-06)

- **london_breakout_au** · strategy → 5Y -0.09R/tr ±0.06 on 1,057, 10Y -0.09R/tr ±0.04 on 2,126; 3Y +0.00 (both long periods below 0, the new rule; archived 2026-10-06)
- **utbot_stc_h1** (TradingView UT Bot + STC, H1) · strategy → 3Y -0.06R/tr ±0.05 on 2,042; 10Y -0.06 ±0.03 on 6,715: below 0 in every period (archived 2026-10-06)
- **macd_rsi_stoch_daily_breakout** (TradingView scan, slow) · strategy → lost money in 3 periods: 3Y -0.06R/tr ±0.13, 5Y -0.04 ±0.09, 10Y -0.01 ±0.07 on 481 (archived 2026-10-06)
- **nas100_orb_retrace** (15-min ORB break, limit at the range middle) · strategy → 3Y +0.003R/tr on 228, 10Y -0.11R/tr ±0.12 on 701; no better than its random-direction placebo (archived 2026-10-06)
- **Break of the 55-day high or low, held until the 20-day opposite extreme (H4, 13 symbols)** · strategy d1_breakout_55_h4 → archived: 3Y -0.008R/tr on 211 (not above +0.02: no edge now), 10Y -18.7R (-0.03R/tr) on 625: none overall (2026-10-09)
- **Supertrend flip with the H4 trend on H1, on silver and ether (gold's and bitcoin's siblings)** · strategy supertrend_h1_siblings → archived: 3Y -0.010R/tr on 339 (not above +0.02: no edge now), 10Y -67.1R (-0.07R/tr) on 953: none overall (2026-10-09)
- **Supertrend flip in the EMA-200 trend on H4, across indices, oil, silver, ether and FX** · strategy supertrend_h4_diversified → archived: 3Y -0.020R/tr on 779 (not above +0.02: no edge now), 10Y -71.7R (-0.03R/tr) on 2378: none overall (2026-10-09)
- **NY 5-Minute Opening Range Breakout on the S&P 500 (index_orb out of sample)** · strategy us500_orb → archived: 3Y -0.107R/tr on 469 (not above +0.02: no edge now), 10Y -114.5R (-0.08R/tr) on 1504: none overall (2026-10-09)
- **Previous-week high/low sweep and reversal, EURUSD only (widened) (as a strategy)** · strategy pwh_pwl_sweep_reversal_eurusd_wide_f → archived: 3Y +0.001R/tr on 490 (not above +0.02: no edge now), 10Y -60.0R (-0.03R/tr) on 1773: none overall (2026-10-09)
## Filters
- **H4 / daily market-structure trend, room to the next H1 level** (levels-trend-filters-orb, -others, 2026-10-06) · no family improved: + and - within each other's intervals (index_orb 10Y +trend_d1 +0.16 vs -trend_d1 +0.14)
- **Narrow CPR, beyond yesterday's high/low, easier open, daily EMA 50/200, beyond yesterday's first 5-minute bar** (orb-research-filters, 2026-10-06) · none passes for index_orb or nas100_orb30_break; narrow CPR was the worse side (index_orb 10Y +0.06 vs wide +0.22, intervals overlapping)
- **Market intraday momentum (the first half hour predicts the last) and Noise-Area momentum** · Krüger replication 2015-2026 (NQ, SPX, Dow, DAX, FTSE M1): US slopes about 0, DAX/FTSE vanish once the overnight gap is removed, 1-3 bp/day net loss; Zarattini 2024 Noise-Area Sharpe about 0 on SPY and ES since 2025 (added 2026-10-07)
- **Grid or martingale with a high win rate** · the TIMETOSHINE live record: 82% wins over 61 days, then −95%; we reject grids by rule (added 2026-10-07)
