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
