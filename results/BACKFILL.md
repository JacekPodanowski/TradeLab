# BACKFILL  2026-10-18 10:38 UTC
cells 2068: done 2068
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run first where 3Y is promising or 1Y or 3Y is positive, the other tracks last in the Lab's free time (held = waiting for 3Y, or for its symbol's history to finish downloading); stale = done under an older cost model, running again under costs v3; score = the version's swing score, its total R ÷ (sd of its daily R × √days) over all its tracks: the climb and the switch compare versions by it (CLAUDE.md task F, docs/EVOLUTION.md §4.2)

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| apex_180d_breakout@v1 | -4.8R 6tr (-0.81R/tr ±0.27) score -2.25 n<100 | +8.1R 20tr (+0.41R/tr ±1.83) score +0.37 n<100 | +8.1R 20tr (+0.41R/tr ±1.83) score +0.37 n<100 ! | +7.9R 31tr (+0.25R/tr ±1.41) score +0.30 n<100 ! |
| apex_180d_breakout_wide@v1 | +47.4R 59tr score +1.23 n<100 | +125.8R 150tr (+0.84R/tr ±0.62) score +2.13 ! | +92.8R 199tr (+0.47R/tr ±0.48) score +1.55 ! | +91.3R 348tr (+0.26R/tr ±0.34) score +1.20 ! |
| bb_rsi_mean_reversion_h4@v1 | +4.6R 128tr (+0.04R/tr ±0.12) score +0.43 | +18.5R 371tr (+0.05R/tr ±0.07) score +0.97 | +20.3R 630tr (+0.03R/tr ±0.06) score +0.81 | +3.2R 1302tr (+0.00R/tr ±0.04) score +0.09 |
| bb_rsi_mean_reversion_h4@v2 | +5.1R 128tr (+0.04R/tr ±0.12) score +0.47 | +20.4R 373tr (+0.05R/tr ±0.07) score +1.07 | +24.2R 633tr (+0.04R/tr ±0.06) score +0.97 | +16.6R 1319tr (+0.01R/tr ±0.04) score +0.48 |
| chandelier_exit_trend@v1 | +2.1R 19tr (+0.11R/tr ±0.56) score +0.32 n<100 | +13.8R 60tr (+0.23R/tr ±0.26) score +1.45 n<100 | +23.2R 97tr (+0.24R/tr ±0.21) score +1.87 n<100 | +17.5R 170tr (+0.10R/tr ±0.15) score +1.12 ! |
| concretum_donchian_trend@v1 | +3.4R 6tr (+0.57R/tr ±1.94) score +0.51 n<100 | +18.3R 16tr (+1.14R/tr ±1.16) score +1.54 n<100 | +5.8R 29tr (+0.20R/tr ±0.72) score +0.47 n<100 | +115.1R 41tr (+2.81R/tr ±3.03) score +1.50 n<100 ! |
| concretum_donchian_trend_wide@v1 | +72.6R 36tr score +1.13 n<100 | +134.0R 112tr (+1.20R/tr ±0.87) score +1.77 ! | +80.9R 172tr (+0.47R/tr ±0.59) score +1.06 ! | +95.1R 316tr (+0.30R/tr ±0.52) score +0.87 ! |
| crypto_donchian_trend@v1 | +7.7R 16tr (+0.48R/tr ±1.18) score +0.68 n<100 | +33.4R 45tr (+0.74R/tr ±0.79) score +1.52 n<100 | +51.1R 69tr (+0.74R/tr ±0.59) score +2.00 n<100 | +73.7R 119tr (+0.62R/tr ±0.46) score +2.14 ! |
| crypto_donchian_trend@v2 | +5.8R 19tr (+0.30R/tr ±0.81) score +0.61 n<100 | +26.7R 50tr (+0.53R/tr ±0.62) score +1.39 n<100 | +40.4R 75tr (+0.54R/tr ±0.48) score +1.80 n<100 | +67.8R 126tr (+0.54R/tr ±0.39) score +2.20 ! |
| crypto_donchian_trend@v3 | -1.5R 24tr (-0.06R/tr ±0.76) score -0.13 n<100 | +15.1R 67tr (+0.22R/tr ±0.53) score +0.69 n<100 | +25.9R 106tr (+0.24R/tr ±0.42) score +0.92 | +31.1R 174tr (+0.18R/tr ±0.34) score +0.82 ! |
| crypto_donchian_trend@v4 | +5.8R 19tr (+0.30R/tr ±0.81) score +0.61 n<100 | +30.6R 57tr (+0.54R/tr ±0.57) score +1.53 n<100 | +36.0R 100tr (+0.36R/tr ±0.38) score +1.52 | +55.0R 163tr (+0.34R/tr ±0.32) score +1.70 ! |
| crypto_ma_momentum_d1@v1 | +4.3R 17tr (+0.25R/tr ±0.91) score +0.47 n<100 | +16.5R 59tr (+0.28R/tr ±0.46) score +1.00 n<100 | +11.7R 95tr (+0.12R/tr ±0.30) score +0.66 n<100 | +88.0R 138tr (+0.64R/tr ±0.98) score +1.07 ! |
| crypto_weekend_monday_continuation_f@v1 | +7.6R 54tr (+0.14R/tr ±0.21) score +0.84 n<100 | +12.3R 175tr (+0.07R/tr ±0.12) score +0.83 | +21.7R 314tr (+0.07R/tr ±0.09) score +1.07 | -37.3R 574tr (-0.06R/tr ±0.06) score -1.39 ! |
| cta_month_turn_strong_year_f@v1 | -14.8R 94tr score -1.15 n<100 | -16.7R 236tr (-0.07R/tr ±0.07) score -1.02 | -13.7R 353tr (-0.04R/tr ±0.05) score -0.69 | +12.0R 635tr (+0.02R/tr ±0.04) score +0.49 ! |
| disc_nas100_h1_252699_up06_f@v1 | -0.6R 74tr (-0.01R/tr ±0.13) score -0.10 n<100 | +18.4R 251tr (+0.07R/tr ±0.09) score +1.35 | +28.0R 408tr (+0.07R/tr ±0.07) score +1.61 | +9.1R 840tr (+0.01R/tr ±0.05) score +0.36 |
| envelope_reversion_index@v1 | +5.8R 53tr (+0.11R/tr ±0.11) score +1.32 n<100 | +12.1R 136tr (+0.09R/tr ±0.08) score +1.38 | +8.7R 193tr (+0.04R/tr ±0.07) score +0.80 | +10.8R 342tr (+0.03R/tr ±0.05) score +0.76 |
| ftse_rebalance_auction_short@v1 | +2.2R 4tr (+0.55R/tr ±0.92) score +0.98 n<100 | +5.5R 12tr (+0.46R/tr ±0.49) score +1.47 n<100 | +6.2R 20tr (+0.31R/tr ±0.43) score +1.16 n<100 | +3.6R 40tr (+0.09R/tr ±0.32) score +0.46 n<100 |
| ftse_rebalance_auction_short_wide@v1 | +0.2R 8tr (+0.03R/tr ±0.61) score +0.11 n<100 | +4.4R 24tr (+0.18R/tr ±0.36) score +0.70 n<100 | +0.9R 40tr (+0.02R/tr ±0.29) score +0.11 n<100 | -6.1R 80tr (-0.08R/tr ±0.20) score -0.49 n<100 |
| fx_carry_calm@v1 | +3.1R 36tr (+0.09R/tr ±0.22) score +0.68 n<100 | +1.7R 84tr (+0.02R/tr ±0.11) score +0.31 n<100 | -2.1R 96tr (-0.02R/tr ±0.10) score -0.36 n<100 | +2.0R 225tr (+0.01R/tr ±0.09) score +0.17 |
| gaussian_macd_rsi@v1 | +7.6R 39tr (+0.19R/tr ±0.23) score +1.35 n<100 | +6.4R 123tr (+0.05R/tr ±0.14) score +0.60 | -4.4R 222tr (-0.02R/tr ±0.11) score -0.30 | -3.9R 455tr (-0.01R/tr ±0.07) score -0.19 |
| ger40_four_ema_long@v1 | +0.3R 427tr (+0.00R/tr ±0.00) score +2.66 | +0.5R 1042tr (+0.00R/tr ±0.00) score +2.80 | +0.6R 1734tr (+0.00R/tr ±0.00) score +2.23 | +0.4R 2910tr (+0.00R/tr ±0.00) score +1.03 |
| ger40_four_ema_long@v2 | +19.5R 427tr (+0.05R/tr ±0.02) score +2.62 | +26.9R 1042tr (+0.03R/tr ±0.01) score +2.77 | +28.4R 1734tr (+0.02R/tr ±0.01) score +2.33 | +24.3R 2910tr (+0.01R/tr ±0.01) score +1.71 |
| ger40_h1_dual_ma_long_trend@v1 | +13.7R 89tr (+0.15R/tr ±0.26) score +0.99 n<100 | +72.4R 283tr (+0.26R/tr ±0.13) score +3.28 | +71.7R 477tr (+0.15R/tr ±0.10) score +2.59 | +102.2R 950tr (+0.11R/tr ±0.07) score +2.76 |
| ger40_h1_dual_ma_long_trend@v2 | +11.6R 89tr (+0.13R/tr ±0.22) score +0.98 n<100 | +70.1R 283tr (+0.25R/tr ±0.13) score +3.27 | +72.1R 477tr (+0.15R/tr ±0.10) score +2.65 | +76.6R 950tr (+0.08R/tr ±0.07) score +2.00 |
| ger40_h1_dual_ma_long_trend@v3 | +15.5R 89tr (+0.17R/tr ±0.24) score +1.22 n<100 | +48.9R 283tr (+0.17R/tr ±0.11) score +2.63 | +47.7R 477tr (+0.10R/tr ±0.08) score +2.10 | +80.6R 950tr (+0.08R/tr ±0.05) score +2.59 |
| ger40_h1_dual_ma_long_trend@v4 | +2.8R 42tr (+0.07R/tr ±0.37) score +0.30 n<100 | +32.1R 173tr (+0.19R/tr ±0.16) score +1.97 | +14.8R 271tr (+0.05R/tr ±0.12) score +0.76 | +44.4R 577tr (+0.08R/tr ±0.08) score +1.62 |
| ger40_h1_dual_ma_long_trend@v5 | +17.6R 83tr (+0.21R/tr ±0.29) score +1.23 n<100 | +76.5R 241tr (+0.32R/tr ±0.16) score +3.25 | +74.3R 405tr (+0.18R/tr ±0.12) score +2.57 | +92.6R 790tr (+0.12R/tr ±0.08) score +2.37 |
| ger40_h1_dual_ma_long_trend@v6 | +22.3R 89tr (+0.25R/tr ±0.30) score +1.39 n<100 | +88.4R 283tr (+0.31R/tr ±0.15) score +3.57 | +91.7R 477tr (+0.19R/tr ±0.11) score +3.03 | +119.5R 950tr (+0.13R/tr ±0.07) score +3.01 |
| ger40_h1_dual_ma_long_trend@v7 | +22.3R 89tr (+0.25R/tr ±0.30) score +1.39 n<100 | +88.4R 283tr (+0.31R/tr ±0.15) score +3.57 | +85.2R 300tr (+0.28R/tr ±0.14) score +3.35 | +92.1R 642tr (+0.14R/tr ±0.08) score +2.84 |
| ger40_late_lunch_long@v1 | +8.4R 79tr (+0.11R/tr ±0.16) score +1.06 n<100 | +13.2R 243tr (+0.05R/tr ±0.10) score +0.89 | +25.3R 425tr (+0.06R/tr ±0.08) score +1.32 | +29.0R 808tr (+0.04R/tr ±0.06) score +1.08 |
| ger40_ma_stack_rsi_engulf_long@v1 | -2.8R 62tr (-0.04R/tr ±0.21) score -0.35 n<100 | +18.0R 182tr (+0.10R/tr ±0.12) score +1.39 | +25.0R 285tr (+0.09R/tr ±0.09) score +1.54 | -1.9R 537tr (-0.00R/tr ±0.07) score -0.09 |
| gold_day_session_trend@v1 | +0.0R 0tr n<100 | +32.2R 182tr (+0.18R/tr ±0.10) score +2.77 | +4.5R 379tr (+0.01R/tr ±0.07) score +0.27 | -28.0R 870tr (-0.03R/tr ±0.05) score -1.13 |
| gold_friday_calendar_long@v1 | +4.7R 49tr (+0.10R/tr ±0.16) score +0.99 n<100 | +12.8R 151tr (+0.08R/tr ±0.10) score +1.42 | +15.4R 254tr (+0.06R/tr ±0.07) score +1.34 | +29.5R 507tr (+0.06R/tr ±0.05) score +1.88 |
| gold_friday_reversal@v1 | -4.3R 51tr (-0.08R/tr ±0.22) score -0.62 n<100 | +7.3R 153tr (+0.05R/tr ±0.17) score +0.47 | +6.7R 255tr (+0.03R/tr ±0.12) score +0.35 | +27.9R 510tr (+0.05R/tr ±0.08) score +1.11 |
| gold_h4_donchian_2r@v1 | +19.0R 57tr (+0.33R/tr ±0.20) score +2.56 n<100 | +40.6R 154tr (+0.26R/tr ±0.13) score +3.42 | +25.5R 226tr (+0.11R/tr ±0.11) score +1.76 | +26.5R 405tr (+0.07R/tr ±0.08) score +1.34 |
| gold_turn_of_month@v1 | +6.4R 14tr (+0.46R/tr ±0.53) score +1.37 n<100 | +10.4R 45tr (+0.23R/tr ±0.28) score +1.34 n<100 | +15.0R 75tr (+0.20R/tr ±0.21) score +1.59 n<100 | +21.3R 150tr (+0.14R/tr ±0.14) score +1.65 |
| golden_cross_h1_gold@v1 | +1.8R 18tr (+0.10R/tr ±0.35) score +0.48 n<100 | +9.4R 56tr (+0.17R/tr ±0.19) score +1.44 n<100 | +14.4R 88tr (+0.16R/tr ±0.15) score +1.75 n<100 | +6.0R 178tr (+0.03R/tr ±0.11) score +0.51 |
| golden_master@v1 | +1.0R 44tr (+0.02R/tr ±0.39) score +0.10 n<100 | +43.0R 141tr (+0.31R/tr ±0.24) score +2.10 | +47.4R 228tr (+0.21R/tr ±0.18) score +1.86 | +26.3R 429tr (+0.06R/tr ±0.13) score +0.78 |
| golden_master@v10 | +5.6R 44tr (+0.13R/tr ±0.43) score +0.47 n<100 | +60.5R 141tr (+0.43R/tr ±0.27) score +2.54 | +66.2R 183tr (+0.36R/tr ±0.23) score +2.50 | +55.4R 311tr (+0.18R/tr ±0.17) score +1.68 |
| golden_master@v2 | +1.0R 44tr (+0.02R/tr ±0.39) score +0.10 n<100 | +36.4R 133tr (+0.27R/tr ±0.24) score +1.82 | +49.4R 195tr (+0.25R/tr ±0.20) score +2.04 | +38.1R 369tr (+0.10R/tr ±0.14) score +1.19 |
| golden_master@v3 | +4.3R 33tr (+0.13R/tr ±0.45) score +0.48 n<100 | +20.3R 85tr (+0.24R/tr ±0.29) score +1.32 n<100 | +21.0R 144tr (+0.15R/tr ±0.22) score +1.08 | -1.8R 286tr (-0.01R/tr ±0.15) score -0.07 |
| golden_master@v4 | +3.0R 44tr (+0.07R/tr ±0.38) score +0.29 n<100 | +49.3R 142tr (+0.35R/tr ±0.23) score +2.42 | +50.8R 231tr (+0.22R/tr ±0.18) score +2.01 | +26.7R 436tr (+0.06R/tr ±0.12) score +0.80 |
| golden_master@v5 | +1.0R 44tr (+0.02R/tr ±0.37) score +0.10 n<100 | +43.1R 142tr (+0.30R/tr ±0.22) score +2.18 | +37.1R 232tr (+0.16R/tr ±0.17) score +1.52 | +11.0R 437tr (+0.03R/tr ±0.12) score +0.34 |
| golden_master@v6 | +2.1R 28tr (+0.08R/tr ±0.48) score +0.26 n<100 | +32.4R 87tr (+0.37R/tr ±0.30) score +2.01 n<100 | +35.1R 155tr (+0.23R/tr ±0.22) score +1.68 | -1.2R 303tr (-0.00R/tr ±0.15) score -0.04 |
| golden_master@v7 | +5.6R 44tr (+0.13R/tr ±0.43) score +0.47 n<100 | +64.2R 142tr (+0.45R/tr ±0.27) score +2.67 | +73.2R 230tr (+0.32R/tr ±0.21) score +2.47 | +44.4R 435tr (+0.10R/tr ±0.14) score +1.17 |
| golden_master@v8 | -2.2R 44tr (-0.05R/tr ±0.39) score -0.21 n<100 | +59.6R 138tr (+0.43R/tr ±0.30) score +2.31 | +77.4R 226tr (+0.34R/tr ±0.24) score +2.34 | +58.7R 430tr (+0.14R/tr ±0.16) score +1.38 |
| golden_master@v9 | +1.7R 50tr (+0.03R/tr ±0.29) score +0.19 n<100 | +8.4R 152tr (+0.06R/tr ±0.15) score +0.62 | +6.7R 252tr (+0.03R/tr ±0.10) score +0.41 | -14.8R 471tr (-0.03R/tr ±0.08) score -0.66 |
| h_ichimoku_tk_cloud@v1 | +33.0R 747tr (+0.04R/tr ±0.08) score +0.82 | +93.4R 2293tr (+0.04R/tr ±0.05) score +1.26 | +173.9R 3834tr (+0.05R/tr ±0.04) score +1.68 | +146.5R 7282tr (+0.02R/tr ±0.03) score +1.05 ! |
| h_turnaround_tuesday@v1 | +5.8R 28tr (+0.21R/tr ±0.12) score +2.04 n<100 | +5.6R 85tr (+0.07R/tr ±0.10) score +0.89 n<100 | +17.6R 171tr (+0.10R/tr ±0.07) score +1.92 | +23.1R 350tr (+0.07R/tr ±0.05) score +1.81 |
| ichimoku_chikou_kijun_di@v1 | -2.8R 47tr (-0.06R/tr ±0.60) score -0.16 n<100 | +6.7R 157tr (+0.04R/tr ±0.31) score +0.23 | -24.7R 278tr (-0.09R/tr ±0.22) score -0.66 | -32.6R 546tr (-0.06R/tr ±0.17) score -0.59 |
| ichimoku_dax_kumo@v1 | -4.0R 41tr (-0.10R/tr ±0.22) score -0.74 n<100 | +4.9R 124tr (+0.04R/tr ±0.18) score +0.36 | +0.3R 234tr (+0.00R/tr ±0.13) score +0.02 | -17.5R 470tr (-0.04R/tr ±0.09) score -0.67 |
| ichimoku_gold_breakout@v1 | +27.5R 116tr (+0.24R/tr ±0.21) score +1.78 | +53.6R 347tr (+0.15R/tr ±0.12) score +2.03 | +31.0R 547tr (+0.06R/tr ±0.10) score +0.97 | +40.6R 1050tr (+0.04R/tr ±0.07) score +0.92 |
| ichimoku_silver_h1@v1 | +9.8R 15tr (+0.65R/tr ±0.53) score +1.86 n<100 | +17.9R 48tr (+0.37R/tr ±0.29) score +2.03 n<100 | +20.5R 77tr (+0.27R/tr ±0.23) score +1.88 n<100 | +24.4R 141tr (+0.17R/tr ±0.17) score +1.72 |
| ichimoku_tk_cloud@v1 | +81.9R 473tr (+0.17R/tr ±0.22) score +1.00 | +231.4R 1451tr (+0.16R/tr ±0.13) score +1.53 | +120.0R 2165tr (+0.06R/tr ±0.10) score +0.68 | -97.3R 4506tr (-0.02R/tr ±0.06) score -0.42 |
| ichimoku_tk_cloud@v2 | +123.3R 602tr (+0.20R/tr ±0.15) score +2.06 | +167.6R 1858tr (+0.09R/tr ±0.08) score +1.64 | +51.4R 3102tr (+0.02R/tr ±0.06) score +0.40 | -320.0R 5747tr (-0.06R/tr ±0.04) score -1.89 |
| index_event_day_ftse_uk100@v1 | -1.1R 8tr (-0.14R/tr ±0.56) score -0.40 n<100 | -3.3R 24tr (-0.14R/tr ±0.31) score -0.58 n<100 | -8.1R 40tr (-0.20R/tr ±0.25) score -1.08 n<100 | -12.5R 80tr (-0.16R/tr ±0.18) score -1.12 n<100 |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) score +0.70 | +60.7R 514tr (+0.12R/tr ±0.16) score +1.25 | +125.0R 868tr (+0.14R/tr ±0.12) score +1.94 | +251.7R 1687tr (+0.15R/tr ±0.09) score +2.72 |
| index_orb@v2 | +19.8R 170tr (+0.12R/tr ±0.25) score +0.78 | +65.9R 508tr (+0.13R/tr ±0.16) score +1.36 | +132.2R 860tr (+0.15R/tr ±0.12) score +2.06 | +259.9R 1676tr (+0.16R/tr ±0.09) score +2.81 |
| index_orb@v3 | +24.9R 170tr (+0.15R/tr ±0.25) score +0.97 | +66.7R 508tr (+0.13R/tr ±0.15) score +1.41 | +123.0R 860tr (+0.14R/tr ±0.12) score +1.98 | +238.1R 1675tr (+0.14R/tr ±0.09) score +2.66 |
| index_orb@v4 | +14.4R 170tr (+0.08R/tr ±0.23) score +0.61 | +56.9R 508tr (+0.11R/tr ±0.15) score +1.21 | +128.6R 860tr (+0.15R/tr ±0.12) score +2.04 | +256.6R 1676tr (+0.15R/tr ±0.09) score +2.82 |
| index_orb@v5 | +10.2R 132tr (+0.08R/tr ±0.26) score +0.48 | +66.4R 428tr (+0.16R/tr ±0.17) score +1.50 | +120.3R 628tr (+0.19R/tr ±0.14) score +2.19 | +247.6R 1116tr (+0.22R/tr ±0.11) score +3.21 |
| index_sma200_timing@v1 | +4.3R 13tr (+0.33R/tr ±0.41) score +1.28 n<100 | +12.9R 29tr (+0.45R/tr ±0.38) score +1.86 n<100 | +12.7R 72tr (+0.18R/tr ±0.17) score +1.67 n<100 | +13.1R 156tr (+0.08R/tr ±0.10) score +1.34 |
| index_tiny_gap_fade@v1 | +35.2R 61tr (+0.58R/tr ±0.79) score +1.13 n<100 | +59.6R 189tr (+0.32R/tr ±0.47) score +1.06 | +96.0R 336tr (+0.29R/tr ±0.35) score +1.26 | -66.2R 599tr (-0.11R/tr ±0.22) score -0.80 |
| index_tom_quarter_end@v1 | +6.0R 14tr (+0.43R/tr ±0.58) score +0.88 n<100 | -7.0R 45tr (-0.16R/tr ±0.26) score -0.69 n<100 | -5.5R 78tr (-0.07R/tr ±0.20) score -0.41 n<100 | +13.5R 144tr (+0.09R/tr ±0.15) score +0.71 |
| index_trend_hold@v1 | +10.4R 100tr (+0.10R/tr ±0.10) score +1.40 | +15.7R 362tr (+0.04R/tr ±0.05) score +1.13 | +2.6R 625tr (+0.00R/tr ±0.03) score +0.17 | -32.6R 1215tr (-0.03R/tr ±0.02) score -1.58 |
| keltner_breakout@v1 | -1.4R 554tr (-0.00R/tr ±0.07) score -0.04 | +109.0R 1641tr (+0.07R/tr ±0.05) score +1.84 | +106.0R 2660tr (+0.04R/tr ±0.04) score +1.46 | +131.1R 4926tr (+0.03R/tr ±0.03) score +1.33 ! |
| keltner_breakout@v10 | +59.5R 370tr (+0.16R/tr ±0.14) score +1.53 | +204.0R 1129tr (+0.18R/tr ±0.09) score +3.01 | +159.2R 1728tr (+0.09R/tr ±0.07) score +2.02 | +232.9R 3139tr (+0.07R/tr ±0.05) score +2.20 ! |
| keltner_breakout@v11 | +68.1R 152tr score +2.94 | +165.8R 533tr score +3.46 | +170.6R 617tr (+0.28R/tr ±0.12) score +3.41 | +248.0R 1145tr (+0.22R/tr ±0.09) score +3.71 ! |
| keltner_breakout@v12 | +51.7R 206tr (+0.25R/tr ±0.20) score +1.82 | +196.6R 711tr (+0.28R/tr ±0.11) score +3.64 | +186.3R 877tr (+0.21R/tr ±0.10) score +3.27 | +252.5R 1620tr (+0.16R/tr ±0.07) score +3.31 ! |
| keltner_breakout@v13 | +34.4R 224tr score +1.40 | +188.2R 837tr (+0.22R/tr ±0.10) score +3.24 | +193.6R 937tr (+0.21R/tr ±0.10) score +3.21 | +319.0R 1721tr (+0.19R/tr ±0.07) score +3.87 ! |
| keltner_breakout@v2 | +12.9R 259tr (+0.05R/tr ±0.11) score +0.62 | +81.0R 957tr (+0.08R/tr ±0.06) score +1.89 | +47.6R 1464tr (+0.03R/tr ±0.05) score +0.96 | +65.0R 2927tr (+0.02R/tr ±0.03) score +0.89 ! |
| keltner_breakout@v3 | +16.3R 583tr (+0.03R/tr ±0.11) score +0.33 | +193.7R 1748tr (+0.11R/tr ±0.07) score +2.14 | +203.3R 2831tr (+0.07R/tr ±0.05) score +1.82 | +257.2R 5209tr (+0.05R/tr ±0.04) score +1.72 ! |
| keltner_breakout@v4 | +14.4R 585tr (+0.02R/tr ±0.11) score +0.30 | +197.7R 1753tr (+0.11R/tr ±0.07) score +2.21 | +209.8R 2837tr (+0.07R/tr ±0.05) score +1.90 | +276.8R 5220tr (+0.05R/tr ±0.04) score +1.87 ! |
| keltner_breakout@v5 | +45.1R 632tr (+0.07R/tr ±0.13) score +0.71 | +252.1R 1919tr (+0.13R/tr ±0.08) score +2.15 | +272.9R 3093tr (+0.09R/tr ±0.06) score +1.87 | +372.5R 5674tr (+0.07R/tr ±0.05) score +1.92 ! |
| keltner_breakout@v6 | +24.8R 373tr (+0.07R/tr ±0.13) score +0.67 | +166.0R 1180tr (+0.14R/tr ±0.08) score +2.43 | +176.7R 1860tr (+0.10R/tr ±0.06) score +2.11 | +251.0R 3454tr (+0.07R/tr ±0.05) score +2.20 ! |
| keltner_breakout@v7 | +29.7R 734tr (+0.04R/tr ±0.10) score +0.51 | +139.5R 2246tr (+0.06R/tr ±0.06) score +1.44 | +146.8R 3667tr (+0.04R/tr ±0.04) score +1.24 | +103.5R 6812tr (+0.02R/tr ±0.03) score +0.63 ! |
| keltner_breakout@v9 | +43.9R 285tr (+0.15R/tr ±0.16) score +1.32 | +201.4R 981tr (+0.21R/tr ±0.09) score +3.13 | +181.7R 1212tr (+0.15R/tr ±0.08) score +2.68 | +268.7R 2205tr (+0.12R/tr ±0.06) score +2.98 ! |
| keltner_d1_trend@v1 | +11.0R 46tr (+0.24R/tr ±0.47) score +0.83 n<100 | +38.6R 131tr (+0.29R/tr ±0.25) score +1.91 | +55.5R 197tr (+0.28R/tr ±0.20) score +2.26 | +43.4R 377tr (+0.12R/tr ±0.13) score +1.42 ! |
| keltner_d1_trend@v2 | +26.4R 60tr (+0.44R/tr ±0.62) score +1.16 n<100 | +56.9R 184tr (+0.31R/tr ±0.26) score +1.82 | +79.8R 280tr (+0.29R/tr ±0.20) score +2.22 | +65.5R 539tr (+0.12R/tr ±0.13) score +1.48 ! |
| keltner_d1_trend@v3 | +12.3R 41tr (+0.30R/tr ±0.52) score +0.96 n<100 | +39.2R 115tr (+0.34R/tr ±0.27) score +2.02 | +46.3R 152tr (+0.30R/tr ±0.24) score +2.03 | +40.1R 288tr (+0.14R/tr ±0.16) score +1.46 ! |
| keltner_d1_trend@v4 | +15.3R 46tr (+0.33R/tr ±0.47) score +1.16 n<100 | +40.6R 126tr (+0.32R/tr ±0.25) score +2.06 | +36.5R 206tr (+0.18R/tr ±0.19) score +1.54 | +21.5R 400tr (+0.05R/tr ±0.12) score +0.73 ! |
| keltner_first_pullback@v1 | -49.0R 124tr (-0.40R/tr ±0.18) score -3.19 | +8.4R 415tr (+0.02R/tr ±0.12) score +0.26 | +2.7R 675tr (+0.00R/tr ±0.10) score +0.07 | -82.0R 1281tr (-0.06R/tr ±0.07) score -1.50 ! |
| liquidity_sweep_mtf_xauusd@v1 | -39.4R 29tr (-1.36R/tr ±0.14) score -3.74 n<100 | -44.0R 32tr (-1.38R/tr ±0.13) score -4.01 n<100 | -44.0R 32tr (-1.38R/tr ±0.13) score -4.00 n<100 | -49.0R 35tr (-1.40R/tr ±0.12) score -4.30 n<100 |
| lw_vol_breakout_f@v1 | +17.5R 247tr (+0.07R/tr ±0.18) score +0.63 | +18.2R 732tr (+0.02R/tr ±0.10) score +0.40 | -36.5R 1210tr (-0.03R/tr ±0.08) score -0.63 | -5.2R 2350tr (-0.00R/tr ±0.06) score -0.06 |
| m15_exhaustion_reversal@v1 | +0.8R 1tr score +1.00 n<100 | -0.1R 7tr (-0.01R/tr ±0.62) score -0.04 n<100 | -1.4R 10tr (-0.14R/tr ±0.52) score -0.45 n<100 | +2.2R 17tr (+0.13R/tr ±0.37) score +0.59 n<100 |
| m15_exhaustion_reversal_wide@v1 | -6.6R 44tr score -1.07 n<100 | -15.2R 95tr score -1.59 n<100 | -34.2R 159tr score -2.67 | -113.2R 369tr score -5.80 |
| nas100_macd_session@v1 | -5.8R 119tr (-0.05R/tr ±0.16) score -0.52 | +17.9R 361tr (+0.05R/tr ±0.09) score +0.92 | +46.3R 599tr (+0.08R/tr ±0.07) score +1.87 | -34.5R 1180tr (-0.03R/tr ±0.05) score -1.01 |
| nas100_macd_session@v2 | -2.4R 75tr (-0.03R/tr ±0.19) score -0.27 n<100 | +14.7R 225tr (+0.07R/tr ±0.11) score +0.97 | +33.6R 360tr (+0.09R/tr ±0.09) score +1.76 | +20.6R 648tr (+0.03R/tr ±0.06) score +0.82 |
| nas100_macd_session@v3 | +2.4R 4tr (+0.60R/tr ±0.89) score +1.08 n<100 | +14.6R 113tr (+0.13R/tr ±0.15) score +1.38 | +26.1R 187tr (+0.14R/tr ±0.12) score +1.93 | +31.3R 337tr (+0.09R/tr ±0.09) score +1.75 |
| nas100_macd_session@v4 | -1.8R 52tr (-0.03R/tr ±0.23) score -0.24 n<100 | +12.9R 185tr (+0.07R/tr ±0.12) score +0.93 | +29.7R 269tr (+0.11R/tr ±0.10) score +1.81 | +39.6R 485tr (+0.08R/tr ±0.07) score +1.83 |
| nas100_macd_us_session@v1 | -10.2R 125tr (-0.08R/tr ±0.14) score -0.99 | +13.5R 371tr (+0.04R/tr ±0.08) score +0.77 | +35.5R 613tr (+0.06R/tr ±0.06) score +1.57 | -40.8R 1207tr (-0.03R/tr ±0.04) score -1.28 |
| pension_rebalance_month_end@v1 | +2.6R 45tr (+0.06R/tr ±0.12) score +0.61 n<100 | -4.9R 130tr (-0.04R/tr ±0.09) score -0.54 | -15.3R 219tr (-0.07R/tr ±0.06) score -1.28 | +0.3R 425tr (+0.00R/tr ±0.05) score +0.02 |
| pgo_breakout_f@v1 | -24.5R 93tr (-0.26R/tr ±0.22) score -1.88 n<100 | +11.9R 275tr (+0.04R/tr ±0.14) score +0.51 | +50.4R 459tr (+0.11R/tr ±0.11) score +1.63 | +80.7R 831tr (+0.10R/tr ±0.08) score +1.93 ! |
| rsi2_index_cfd_dip@v1 | +8.3R 24tr (+0.34R/tr ±0.23) score +1.97 n<100 | +11.6R 89tr (+0.13R/tr ±0.13) score +1.38 n<100 | +10.6R 117tr (+0.09R/tr ±0.12) score +1.06 | +8.0R 212tr (+0.04R/tr ±0.09) score +0.54 |
| stoch_daily_breakout_xauusd_h1@v1 | +17.9R 98tr (+0.18R/tr ±0.15) score +2.16 n<100 | +20.7R 229tr (+0.09R/tr ±0.09) score +1.80 | +18.4R 344tr (+0.05R/tr ±0.07) score +1.33 | +10.1R 659tr (+0.02R/tr ±0.05) score +0.55 |
| supertrend_ema200_trend@v1 | +26.8R 223tr (+0.12R/tr ±0.12) score +1.63 | +59.2R 639tr (+0.09R/tr ±0.07) score +2.08 | +40.2R 1004tr (+0.04R/tr ±0.05) score +1.20 | +84.3R 1754tr (+0.05R/tr ±0.05) score +1.61 ! |
| supertrend_ema200_trend@v10 | +53.0R 212tr (+0.25R/tr ±0.19) score +2.10 | +148.1R 579tr (+0.26R/tr ±0.12) score +3.39 | +168.7R 915tr (+0.18R/tr ±0.09) score +3.20 | +224.1R 1635tr (+0.14R/tr ±0.07) score +3.01 ! |
| supertrend_ema200_trend@v11 | +22.7R 91tr (+0.25R/tr ±0.26) score +1.56 n<100 | +78.4R 247tr (+0.32R/tr ±0.21) score +2.54 | +89.2R 381tr (+0.23R/tr ±0.15) score +2.62 | +143.6R 707tr (+0.20R/tr ±0.11) score +2.91 ! |
| supertrend_ema200_trend@v12 | +64.2R 176tr (+0.36R/tr ±0.19) score +2.94 | +115.7R 468tr (+0.25R/tr ±0.12) score +3.24 | +114.1R 672tr (+0.17R/tr ±0.09) score +2.85 | +202.4R 1114tr (+0.18R/tr ±0.08) score +3.36 ! |
| supertrend_ema200_trend@v13 | +69.0R 167tr (+0.41R/tr ±0.19) score +3.19 | +130.0R 436tr (+0.30R/tr ±0.13) score +3.70 | +139.8R 512tr (+0.27R/tr ±0.12) score +3.71 | +220.5R 815tr (+0.27R/tr ±0.11) score +3.94 ! |
| supertrend_ema200_trend@v14 | +55.7R 133tr (+0.42R/tr ±0.22) score +2.98 | +117.6R 398tr (+0.30R/tr ±0.13) score +3.52 | +120.3R 438tr (+0.27R/tr ±0.13) score +3.51 | +191.2R 717tr (+0.27R/tr ±0.11) score +3.70 ! |
| supertrend_ema200_trend@v2 | +29.1R 169tr (+0.17R/tr ±0.15) score +1.97 | +52.7R 471tr (+0.11R/tr ±0.08) score +2.19 | +61.2R 755tr (+0.08R/tr ±0.07) score +1.96 | +125.7R 1312tr (+0.10R/tr ±0.06) score +2.56 ! |
| supertrend_ema200_trend@v3 | +23.9R 108tr (+0.22R/tr ±0.26) score +1.09 | +35.0R 313tr (+0.11R/tr ±0.14) score +1.08 | +47.0R 493tr (+0.10R/tr ±0.12) score +1.14 | +65.0R 882tr (+0.07R/tr ±0.09) score +1.10 ! |
| supertrend_ema200_trend@v4 | +56.4R 169tr (+0.33R/tr ±0.24) score +2.35 | +98.9R 471tr (+0.21R/tr ±0.14) score +2.55 | +105.2R 755tr (+0.14R/tr ±0.11) score +2.12 | +223.3R 1312tr (+0.17R/tr ±0.09) score +2.86 ! |
| supertrend_ema200_trend@v5 | +32.6R 94tr (+0.35R/tr ±0.27) score +2.05 n<100 | +54.1R 274tr (+0.20R/tr ±0.18) score +1.83 | +44.6R 479tr (+0.09R/tr ±0.12) score +1.25 | +148.9R 845tr (+0.18R/tr ±0.12) score +2.24 ! |
| supertrend_ema200_trend@v6 | +56.0R 129tr (+0.43R/tr ±0.28) score +2.56 | +97.0R 368tr (+0.26R/tr ±0.16) score +2.75 | +95.3R 596tr (+0.16R/tr ±0.13) score +2.09 | +187.0R 1033tr (+0.18R/tr ±0.11) score +2.77 ! |
| supertrend_ema200_trend@v7 | +56.3R 169tr (+0.33R/tr ±0.24) score +2.34 | +99.6R 471tr (+0.21R/tr ±0.14) score +2.57 | +105.9R 755tr (+0.14R/tr ±0.11) score +2.13 | +224.7R 1312tr (+0.17R/tr ±0.09) score +2.87 ! |
| supertrend_ema200_trend@v8 | +54.7R 169tr (+0.32R/tr ±0.26) score +2.09 | +113.8R 471tr (+0.24R/tr ±0.16) score +2.56 | +120.0R 755tr (+0.16R/tr ±0.13) score +2.09 | +238.8R 1312tr (+0.18R/tr ±0.11) score +2.65 ! |
| supertrend_ema200_trend@v9 | +73.7R 276tr (+0.27R/tr ±0.14) score +2.97 | +133.1R 765tr (+0.17R/tr ±0.09) score +3.07 | +148.0R 1202tr (+0.12R/tr ±0.07) score +3.00 | +234.9R 2135tr (+0.11R/tr ±0.05) score +3.15 ! |
| three_down_close_50sma@v1 | +0.8R 11tr (+0.07R/tr ±0.44) score +0.26 n<100 | +10.7R 41tr (+0.26R/tr ±0.22) score +1.69 n<100 | +16.7R 70tr (+0.24R/tr ±0.20) score +1.55 n<100 | +5.9R 136tr (+0.04R/tr ±0.14) score +0.43 |
| tokyo_fix_gotobi@v1 | +42.0R 162tr (+0.26R/tr ±0.09) score +2.69 | +87.9R 492tr (+0.18R/tr ±0.05) score +3.33 | +134.9R 813tr (+0.17R/tr ±0.04) score +4.41 | +126.4R 1629tr (+0.08R/tr ±0.02) score +3.35 |
| tokyo_fix_gotobi@v2 | +20.9R 213tr (+0.10R/tr ±0.08) score +1.22 | +84.5R 639tr (+0.13R/tr ±0.05) score +2.83 | +150.3R 1071tr (+0.14R/tr ±0.03) score +4.19 | +293.9R 2139tr (+0.14R/tr ±0.10) score +1.79 |
| tokyo_fix_gotobi@v3 | +45.6R 174tr (+0.26R/tr ±0.08) score +2.90 | +93.8R 531tr (+0.18R/tr ±0.05) score +3.49 | +138.6R 873tr (+0.16R/tr ±0.04) score +4.37 | +135.3R 1755tr (+0.08R/tr ±0.02) score +3.46 |
| tokyo_fix_gotobi@v4 | +20.5R 162tr (+0.13R/tr ±0.09) score +1.39 | +67.3R 492tr (+0.14R/tr ±0.06) score +2.32 | +102.9R 813tr (+0.13R/tr ±0.04) score +3.04 | +107.5R 1629tr (+0.07R/tr ±0.03) score +2.47 |
| tokyo_fix_gotobi@v5 | +28.8R 162tr (+0.18R/tr ±0.06) score +2.76 | +64.0R 492tr (+0.13R/tr ±0.03) score +3.63 | +94.6R 813tr (+0.12R/tr ±0.02) score +4.60 | +95.4R 1629tr (+0.06R/tr ±0.02) score +3.79 |
| tsmom_sign_12m_monthly@v1 | +3.6R 75tr (+0.05R/tr ±0.09) score +0.69 n<100 | +11.7R 206tr (+0.06R/tr ±0.06) score +1.08 | +9.6R 321tr (+0.03R/tr ±0.05) score +0.69 | -16.9R 686tr (-0.02R/tr ±0.03) score -0.91 ! |
| turtle_fixed_bracket@v1 | +28.1R 96tr (+0.29R/tr ±0.30) score +1.55 n<100 | +12.0R 280tr (+0.04R/tr ±0.17) score +0.41 | +12.4R 433tr (+0.03R/tr ±0.14) score +0.33 | -66.0R 891tr (-0.07R/tr ±0.09) score -1.24 |
| turtle_fixed_bracket@v2 | +38.8R 80tr (+0.49R/tr ±0.47) score +1.52 n<100 | +40.4R 266tr (+0.15R/tr ±0.20) score +1.14 | +15.2R 459tr (+0.03R/tr ±0.14) score +0.37 | -9.0R 925tr (-0.01R/tr ±0.10) score -0.15 |
| usd_month_end_hedge_flow@v1 | -3.0R 44tr (-0.07R/tr ±0.15) score -0.42 n<100 | +20.5R 140tr (+0.15R/tr ±0.08) score +1.61 | +0.6R 232tr (+0.00R/tr ±0.07) score +0.04 | +14.4R 452tr (+0.03R/tr ±0.05) score +0.62 |
| usdjpy_spx_selloff_rebound@v1 | +11.8R 59tr (+0.20R/tr ±0.29) score +1.13 n<100 | +22.3R 179tr (+0.12R/tr ±0.16) score +1.27 | +19.5R 311tr (+0.06R/tr ±0.12) score +0.87 | +42.8R 593tr (+0.07R/tr ±0.09) score +1.36 |
| volatility_regime_momentum@v1 | +10.0R 92tr (+0.11R/tr ±0.08) score +2.03 n<100 | +14.4R 267tr (+0.05R/tr ±0.05) score +1.78 | +16.3R 375tr (+0.04R/tr ±0.04) score +1.71 | +3.9R 689tr (+0.01R/tr ±0.03) score +0.30 ! |
| vortex_approx_15m@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 ! |
| vwap_trend_pullback@v1 | +22.8R 207tr (+0.11R/tr ±0.24) score +0.58 | +87.9R 518tr (+0.17R/tr ±0.15) score +1.64 | +151.9R 785tr (+0.19R/tr ±0.13) score +2.21 | +93.0R 1282tr (+0.07R/tr ±0.10) score +1.03 ! |
| w52wh_long@v1 | +3.9R 45tr (+0.09R/tr ±0.23) score +0.59 n<100 | +8.7R 85tr (+0.10R/tr ±0.16) score +1.02 n<100 | +13.7R 105tr (+0.13R/tr ±0.14) score +1.50 | +18.9R 227tr (+0.08R/tr ±0.09) score +1.43 |
| williams_r_trend_pullback@v1 | +29.9R 126tr (+0.24R/tr ±0.23) score +1.60 | +28.4R 363tr (+0.08R/tr ±0.13) score +0.95 | +15.4R 528tr (+0.03R/tr ±0.10) score +0.45 | +11.8R 962tr (+0.01R/tr ±0.07) score +0.26 ! |
| xagusd_h1_ema_cross@v1 | +3.4R 14tr (+0.24R/tr ±0.61) score +0.65 n<100 | +3.4R 14tr (+0.24R/tr ±0.61) score +0.65 n<100 | +3.4R 14tr (+0.24R/tr ±0.61) score +0.65 n<100 | +3.4R 16tr (+0.22R/tr ±0.56) score +0.64 n<100 |
| xagusd_h1_ema_cross@v2 | +3.2R 6tr (+0.54R/tr ±0.77) score +1.12 n<100 | +3.7R 8tr (+0.47R/tr ±0.58) score +1.27 n<100 | +2.1R 15tr (+0.14R/tr ±0.41) score +0.57 n<100 | +5.1R 28tr (+0.18R/tr ±0.38) score +0.80 n<100 |
| xagusd_h1_ema_cross_wide@v1 | -5.8R 64tr (-0.09R/tr ±0.24) score -0.58 n<100 | -39.5R 152tr (-0.26R/tr ±0.14) score -2.87 | -46.9R 256tr (-0.18R/tr ±0.12) score -2.22 | -88.1R 392tr (-0.22R/tr ±0.10) score -3.39 ! |
| xauusd_cme_reopen_drift@v1 | +11.7R 205tr (+0.06R/tr ±0.05) score +1.82 | +12.5R 609tr (+0.02R/tr ±0.02) score +1.49 | -12.6R 1020tr (-0.01R/tr ±0.02) score -1.27 | -69.4R 2046tr (-0.03R/tr ±0.01) score -4.60 |
| xauusd_d1_regime_pullback@v1 | +4.3R 41tr (+0.11R/tr ±0.10) score +1.62 n<100 | +8.5R 185tr (+0.05R/tr ±0.04) score +2.03 | +9.8R 242tr (+0.04R/tr ±0.04) score +1.88 | +3.7R 526tr (+0.01R/tr ±0.02) score +0.68 |
| xauusd_friday_long@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 |
| xauusd_h1_trend_follow_or@v1 | +3.4R 244tr (+0.01R/tr ±0.10) score +0.22 | +20.6R 735tr (+0.03R/tr ±0.06) score +0.79 | -2.0R 1164tr (-0.00R/tr ±0.05) score -0.06 | -104.6R 2242tr (-0.05R/tr ±0.03) score -2.27 |
| xauusd_h4_breakout_ema@v1 | +23.8R 43tr (+0.55R/tr ±0.36) score +2.35 n<100 | +43.4R 114tr (+0.38R/tr ±0.22) score +2.76 | +45.7R 168tr (+0.27R/tr ±0.18) score +2.50 | +32.6R 325tr (+0.10R/tr ±0.13) score +1.32 |
| xauusd_h4_breakout_ema@v2 | +23.8R 43tr (+0.55R/tr ±0.36) score +2.35 n<100 | +43.4R 114tr (+0.38R/tr ±0.22) score +2.76 | +46.6R 142tr (+0.33R/tr ±0.19) score +2.73 | +40.9R 241tr (+0.17R/tr ±0.15) score +1.91 |
| xauusd_h4_breakout_ema@v3 | +23.8R 43tr (+0.55R/tr ±0.36) score +2.35 n<100 | +48.4R 106tr (+0.46R/tr ±0.23) score +3.14 | +46.2R 111tr (+0.42R/tr ±0.22) score +2.94 | +47.5R 178tr (+0.27R/tr ±0.17) score +2.51 |
| xauusd_h4_donchian@v1 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.78 n<100 | +52.3R 103tr (+0.51R/tr ±0.24) score +3.34 | +49.5R 156tr (+0.32R/tr ±0.19) score +2.71 | +40.7R 291tr (+0.14R/tr ±0.14) score +1.69 |
| xauusd_h4_donchian@v2 | +16.2R 25tr (+0.65R/tr ±0.50) score +2.02 n<100 | +31.3R 77tr (+0.41R/tr ±0.28) score +2.33 n<100 | +29.7R 116tr (+0.26R/tr ±0.22) score +1.88 | +26.7R 218tr (+0.12R/tr ±0.16) score +1.28 |
| xauusd_h4_donchian@v3 | +21.5R 24tr (+0.89R/tr ±0.73) score +1.91 n<100 | +36.6R 72tr (+0.51R/tr ±0.42) score +1.95 n<100 | +23.7R 118tr (+0.20R/tr ±0.29) score +1.14 | +33.6R 224tr (+0.15R/tr ±0.22) score +1.12 |
| xauusd_h4_donchian@v4 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.78 n<100 | +52.3R 103tr (+0.51R/tr ±0.24) score +3.34 | +49.5R 156tr (+0.32R/tr ±0.19) score +2.71 | +40.7R 291tr (+0.14R/tr ±0.14) score +1.69 |
| xauusd_h4_donchian@v5 | +23.3R 40tr (+0.58R/tr ±0.35) score +2.59 n<100 | +52.8R 105tr (+0.50R/tr ±0.21) score +3.68 | +43.3R 160tr (+0.27R/tr ±0.17) score +2.58 | +45.4R 301tr (+0.15R/tr ±0.12) score +2.05 |
| xauusd_h4_donchian@v6 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.77 n<100 | +52.3R 103tr (+0.51R/tr ±0.24) score +3.34 | +52.2R 131tr (+0.40R/tr ±0.21) score +3.07 | +41.8R 215tr (+0.19R/tr ±0.16) score +2.00 |
| xauusd_h4_donchian@v7 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.77 n<100 | +54.8R 95tr (+0.58R/tr ±0.25) score +3.61 n<100 | +52.6R 100tr (+0.53R/tr ±0.24) score +3.40 | +49.9R 160tr (+0.31R/tr ±0.19) score +2.69 |
| xauusd_vwap_ema_regime@v1 | +78.1R 378tr (+0.21R/tr ±0.31) score +1.07 | +78.7R 1219tr (+0.06R/tr ±0.15) score +0.66 | -196.1R 2118tr (-0.09R/tr ±0.11) score -1.32 | -395.0R 4237tr (-0.09R/tr ±0.08) score -1.87 |
| xrp_d1_adx_directional@v1 | -0.6R 4tr (-0.16R/tr ±0.50) score -0.57 n<100 | +16.4R 18tr (+0.91R/tr ±1.70) score +0.89 n<100 | +18.7R 30tr (+0.62R/tr ±1.02) score +1.01 n<100 | +31.6R 59tr (+0.53R/tr ±0.61) score +1.45 n<100 ! |
| xrp_d1_adx_directional_wide@v1 | -7.4R 35tr (-0.21R/tr ±0.13) score -2.26 n<100 | +19.1R 96tr (+0.20R/tr ±0.34) score +0.90 n<100 ! | +23.2R 140tr (+0.17R/tr ±0.24) score +1.07 ! | +38.9R 220tr (+0.18R/tr ±0.18) score +1.56 ! |
| xrp_d1_bb_breakout@v1 | +1.7R 5tr (+0.33R/tr ±0.58) score +0.95 n<100 | +21.4R 22tr (+0.97R/tr ±1.62) score +0.99 n<100 | +26.6R 36tr (+0.74R/tr ±1.01) score +1.20 n<100 | +39.5R 60tr (+0.66R/tr ±0.71) score +1.51 n<100 ! |
| xrp_d1_bb_breakout_wide@v1 | +3.3R 36tr (+0.09R/tr ±0.17) score +0.88 n<100 | +32.4R 111tr (+0.29R/tr ±0.34) score +1.39 ! | +39.2R 154tr (+0.25R/tr ±0.26) score +1.62 ! | +57.7R 235tr (+0.25R/tr ±0.20) score +1.97 ! |
| xtiusd_monday_short@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 ! |

## Costs: the old cost model next to v3
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v3 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result finds not promising run again last, in the Lab's free time).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| ichimoku_tk_cloud@v1 | v2 +0.184R/tr n=473 → +0.173R/tr n=473 9/9 | v2 +0.178R/tr n=1451 → +0.159R/tr n=1451 9/9 | v2 +0.068R/tr n=2165 → +0.055R/tr n=2165 9/9 | v2 -0.002R/tr n=4503 → -0.022R/tr n=4506 9/9 |
| index_orb@v1 | v2 +0.104R/tr n=172 → +0.104R/tr n=172 1/1 | v2 +0.118R/tr n=514 → +0.118R/tr n=514 1/1 | v2 +0.144R/tr n=868 → +0.144R/tr n=868 1/1 | v2 +0.150R/tr n=1687 → +0.149R/tr n=1687 1/1 |
| index_orb@v2 | v2 +0.117R/tr n=170 → +0.117R/tr n=170 1/1 | v2 +0.130R/tr n=508 → +0.130R/tr n=508 1/1 | v2 +0.154R/tr n=860 → +0.154R/tr n=860 1/1 | v2 +0.155R/tr n=1676 → +0.155R/tr n=1676 1/1 |
| supertrend_ema200_trend@v1 | v2 +0.118R/tr n=223 → +0.120R/tr n=223 4/4 | v2 +0.089R/tr n=639 → +0.093R/tr n=639 4/4 | v2 +0.036R/tr n=1004 → +0.040R/tr n=1004 4/4 | v2 +0.040R/tr n=1754 → +0.048R/tr n=1754 4/4 |
| supertrend_ema200_trend@v2 | v2 +0.170R/tr n=169 → +0.172R/tr n=169 4/4 | v2 +0.108R/tr n=471 → +0.112R/tr n=471 4/4 | v2 +0.077R/tr n=755 → +0.081R/tr n=755 4/4 | v2 +0.087R/tr n=1312 → +0.096R/tr n=1312 4/4 |
| supertrend_ema200_trend@v3 | v2 +0.220R/tr n=108 → +0.222R/tr n=108 4/4 | v2 +0.109R/tr n=313 → +0.112R/tr n=313 4/4 | v2 +0.092R/tr n=493 → +0.095R/tr n=493 4/4 | v2 +0.067R/tr n=882 → +0.074R/tr n=882 4/4 |
| w52wh_long@v1 | v2 +0.087R/tr n=45 → +0.087R/tr n=45 3/3 | v2 +0.102R/tr n=85 → +0.102R/tr n=85 3/3 | v2 +0.131R/tr n=105 → +0.131R/tr n=105 3/3 | v2 +0.085R/tr n=227 → +0.083R/tr n=227 3/3 |
| xagusd_h1_ema_cross@v1 | v2 +0.236R/tr n=14 → +0.243R/tr n=14 1/1 | v2 +0.236R/tr n=14 → +0.243R/tr n=14 1/1 | v2 +0.236R/tr n=14 → +0.243R/tr n=14 1/1 | v2 +0.208R/tr n=16 → +0.215R/tr n=16 1/1 |
| xauusd_h4_breakout_ema@v1 | v2 +0.553R/tr n=43 → +0.554R/tr n=43 1/1 | v2 +0.380R/tr n=114 → +0.381R/tr n=114 1/1 | v2 +0.271R/tr n=168 → +0.272R/tr n=168 1/1 | v2 +0.100R/tr n=325 → +0.100R/tr n=325 1/1 |
| xauusd_h4_donchian@v1 | v2 +0.694R/tr n=39 → +0.695R/tr n=39 1/1 | v2 +0.507R/tr n=103 → +0.507R/tr n=103 1/1 | v2 +0.317R/tr n=156 → +0.318R/tr n=156 1/1 | v2 +0.139R/tr n=291 → +0.140R/tr n=291 1/1 |

5Y/10Y re-gated on the new 3Y result: 5 newly last in the queue (they ran under the old costs), 0 newly promising (they never ran), 0 still held
Newly last in the queue:
- ichimoku_tk_cloud@v1|US500|H1: 3Y -0.072R/tr n=187 → -0.118R/tr n=187
- ichimoku_tk_cloud@v1|US500|H4: 3Y -0.006R/tr n=56 → -0.027R/tr n=56
- ichimoku_tk_cloud@v1|US500|M30: 3Y -0.166R/tr n=274 → -0.192R/tr n=274
- supertrend_ema200_trend@v3|BTCUSD|H1: 3Y -0.153R/tr n=102 → -0.150R/tr n=102
- w52wh_long@v1|NAS100|H4: 3Y -0.104R/tr n=29 → -0.106R/tr n=29

Data warnings (months without bars or thin ones):
- apex_180d_breakout@v1|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout@v1|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- apex_180d_breakout_wide@v1|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- apex_180d_breakout_wide@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- apex_180d_breakout_wide@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- apex_180d_breakout_wide@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- apex_180d_breakout_wide@v1|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- apex_180d_breakout_wide@v1|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- chandelier_exit_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- concretum_donchian_trend_wide@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- concretum_donchian_trend_wide@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- concretum_donchian_trend_wide@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- concretum_donchian_trend_wide@v1|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- concretum_donchian_trend_wide@v1|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- crypto_donchian_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v3|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_ma_momentum_d1@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_ma_momentum_d1@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_weekend_monday_continuation_f@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_weekend_monday_continuation_f@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- cta_month_turn_strong_year_f@v1|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- h_ichimoku_tk_cloud@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- h_ichimoku_tk_cloud@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v1|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v10|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v10|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v11|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v11|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v11|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v11|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v12|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v12|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v13|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v13|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v2|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v2|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v3|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v3|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v4|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v4|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v5|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v5|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v6|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v6|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v7|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v7|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v9|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v9|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_d1_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v2|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v3|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v4|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v4|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_first_pullback@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_first_pullback@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- pgo_breakout_f@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v10|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v11|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v12|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v13|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v14|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v4|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v5|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v6|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v7|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v8|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v9|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- tsmom_sign_12m_monthly@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- volatility_regime_momentum@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- vortex_approx_15m@v1|BTCUSD|M15|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- vwap_trend_pullback@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- williams_r_trend_pullback@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xagusd_h1_ema_cross_wide@v1|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- xagusd_h1_ema_cross_wide@v1|XNGUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 6 thin months (2017-07, 2018-07, 2019-03, 2019-04 ...)
- xagusd_h1_ema_cross_wide@v1|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xagusd_h1_ema_cross_wide@v1|ETHUSD|H1|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_adx_directional@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional_wide@v1|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_adx_directional_wide@v1|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_adx_directional_wide@v1|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_adx_directional_wide@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_adx_directional_wide@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_adx_directional_wide@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_adx_directional_wide@v1|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_adx_directional_wide@v1|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xtiusd_monday_short@v1|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
