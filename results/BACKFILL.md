# BACKFILL  2026-11-12 20:44 UTC
cells 1536: done 1536
engine: ready
read: `n<100` = too few trades to conclude anything; (mean R/trade ±90% interval): an edge shows only when the interval stays above 0; ! = data warning (below); 5Y/10Y run first where 3Y is promising or 1Y or 3Y is positive, the other tracks last in the Lab's free time (held = waiting for 3Y, or for its symbol's history to finish downloading); stale = done under an older cost model, running again under costs v3; score = the version's swing score, its total R ÷ (sd of its daily R × √days) over all its tracks: the climb and the switch compare versions by it (CLAUDE.md task F, docs/EVOLUTION.md §4.2)

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| band_ibs_daily_reversion@v1 | +3.2R 27tr (+0.12R/tr ±0.13) score +1.04 n<100 | +5.2R 82tr (+0.06R/tr ±0.07) score +1.27 n<100 | +8.8R 159tr (+0.06R/tr ±0.04) score +1.75 | +10.8R 289tr (+0.04R/tr ±0.03) score +1.57 |
| crude_oil_ma_reversion@v1 | +5.9R 9tr (+0.66R/tr ±0.76) score +1.35 n<100 | +10.8R 38tr (+0.28R/tr ±0.35) score +1.29 n<100 | +8.1R 70tr (+0.12R/tr ±0.24) score +0.77 n<100 | -2.2R 119tr (-0.02R/tr ±0.18) score -0.16 ! |
| crypto_donchian_trend@v1 | +7.7R 16tr (+0.48R/tr ±1.18) score +0.68 n<100 | +33.4R 45tr (+0.74R/tr ±0.79) score +1.52 n<100 | +51.1R 69tr (+0.74R/tr ±0.59) score +2.00 n<100 | +73.7R 119tr (+0.62R/tr ±0.46) score +2.14 ! |
| crypto_donchian_trend@v2 | +5.8R 19tr (+0.30R/tr ±0.81) score +0.61 n<100 | +26.7R 50tr (+0.53R/tr ±0.62) score +1.39 n<100 | +40.4R 75tr (+0.54R/tr ±0.48) score +1.80 n<100 | +67.8R 126tr (+0.54R/tr ±0.39) score +2.20 ! |
| crypto_donchian_trend@v3 | -1.5R 24tr (-0.06R/tr ±0.76) score -0.13 n<100 | +15.1R 67tr (+0.22R/tr ±0.53) score +0.69 n<100 | +25.9R 106tr (+0.24R/tr ±0.42) score +0.92 | +31.1R 174tr (+0.18R/tr ±0.34) score +0.82 ! |
| crypto_donchian_trend@v4 | +5.8R 19tr (+0.30R/tr ±0.81) score +0.61 n<100 | +30.6R 57tr (+0.54R/tr ±0.57) score +1.53 n<100 | +36.0R 100tr (+0.36R/tr ±0.38) score +1.52 | +55.0R 163tr (+0.34R/tr ±0.32) score +1.70 ! |
| eu_close_selloff_continuation_f@v1 | +12.8R 31tr (+0.41R/tr ±0.34) score +1.46 n<100 | +14.4R 85tr (+0.17R/tr ±0.21) score +1.11 n<100 | +23.4R 183tr (+0.13R/tr ±0.15) score +1.21 | +64.5R 313tr (+0.21R/tr ±0.11) score +2.49 |
| eu_close_selloff_continuation_f@v2 | +7.4R 96tr (+0.08R/tr ±0.18) score +0.53 n<100 | +21.6R 275tr (+0.08R/tr ±0.11) score +0.88 | +22.5R 516tr (+0.04R/tr ±0.08) score +0.68 | +53.4R 881tr (+0.06R/tr ±0.07) score +1.19 |
| eu_close_selloff_continuation_f@v3 | +12.7R 31tr (+0.41R/tr ±0.34) score +1.45 n<100 | +16.5R 87tr (+0.19R/tr ±0.21) score +1.23 n<100 | +30.9R 192tr (+0.16R/tr ±0.14) score +1.50 | +64.5R 334tr (+0.19R/tr ±0.11) score +2.38 |
| eu_close_selloff_continuation_f@v4 | +12.7R 56tr (+0.23R/tr ±0.23) score +1.28 n<100 | +10.8R 142tr (+0.08R/tr ±0.15) score +0.71 | +20.2R 329tr (+0.06R/tr ±0.10) score +0.85 | +82.5R 575tr (+0.14R/tr ±0.08) score +2.51 |
| eu_close_selloff_continuation_f@v5 | +9.3R 21tr (+0.44R/tr ±0.45) score +1.17 n<100 | +15.4R 62tr (+0.25R/tr ±0.25) score +1.36 n<100 | +31.0R 140tr (+0.22R/tr ±0.17) score +1.82 | +59.3R 237tr (+0.25R/tr ±0.13) score +2.66 |
| eu_close_selloff_continuation_f@v6 | +6.2R 40tr (+0.16R/tr ±0.28) score +0.70 n<100 | +11.1R 108tr (+0.10R/tr ±0.17) score +0.81 | +25.5R 258tr (+0.10R/tr ±0.11) score +1.21 | +67.9R 438tr (+0.15R/tr ±0.09) score +2.42 |
| first_15m_candle_direction@v1 | +14.4R 514tr (+0.03R/tr ±0.07) score +0.55 | +45.1R 1543tr (+0.03R/tr ±0.04) score +0.89 | +83.7R 2572tr (+0.03R/tr ±0.03) score +1.29 | -79.8R 5130tr (-0.02R/tr ±0.02) score -0.90 |
| first_hour_range_continuation@v1 | -3.7R 11tr (-0.34R/tr ±0.46) score -1.10 n<100 | +14.6R 27tr (+0.54R/tr ±0.68) score +1.06 n<100 | +14.6R 37tr (+0.40R/tr ±0.52) score +1.02 n<100 | +60.6R 100tr (+0.61R/tr ±0.44) score +1.75 |
| ftse_event_day_auction_short@v1 | +1.6R 8tr (+0.20R/tr ±0.42) score +0.80 n<100 | +5.1R 24tr (+0.21R/tr ±0.24) score +1.41 n<100 | +5.5R 39tr (+0.14R/tr ±0.23) score +1.01 n<100 | +22.1R 78tr (+0.28R/tr ±0.19) score +2.34 n<100 |
| gap_down_continuation_ny_open@v1 | -43.4R 135tr (-0.32R/tr ±0.18) score -2.17 | +21.3R 371tr (+0.06R/tr ±0.15) score +0.50 | +36.3R 722tr (+0.05R/tr ±0.11) score +0.56 | -149.8R 1293tr (-0.12R/tr ±0.08) score -1.93 |
| ger40_h1_dual_ma_long_trend@v1 | +13.7R 89tr (+0.15R/tr ±0.26) score +0.99 n<100 | +72.4R 283tr (+0.26R/tr ±0.13) score +3.28 | +71.7R 477tr (+0.15R/tr ±0.10) score +2.59 | +102.2R 950tr (+0.11R/tr ±0.07) score +2.76 |
| ger40_h1_dual_ma_long_trend@v2 | +11.6R 89tr (+0.13R/tr ±0.22) score +0.98 n<100 | +70.1R 283tr (+0.25R/tr ±0.13) score +3.27 | +72.1R 477tr (+0.15R/tr ±0.10) score +2.65 | +76.6R 950tr (+0.08R/tr ±0.07) score +2.00 |
| ger40_h1_dual_ma_long_trend@v3 | +15.5R 89tr (+0.17R/tr ±0.24) score +1.22 n<100 | +48.9R 283tr (+0.17R/tr ±0.11) score +2.63 | +47.7R 477tr (+0.10R/tr ±0.08) score +2.10 | +80.6R 950tr (+0.08R/tr ±0.05) score +2.59 |
| ger40_h1_dual_ma_long_trend@v4 | +2.8R 42tr (+0.07R/tr ±0.37) score +0.30 n<100 | +32.1R 173tr (+0.19R/tr ±0.16) score +1.97 | +14.8R 271tr (+0.05R/tr ±0.12) score +0.76 | +44.4R 577tr (+0.08R/tr ±0.08) score +1.62 |
| ger40_h1_dual_ma_long_trend@v5 | +17.6R 83tr (+0.21R/tr ±0.29) score +1.23 n<100 | +76.5R 241tr (+0.32R/tr ±0.16) score +3.25 | +74.3R 405tr (+0.18R/tr ±0.12) score +2.57 | +92.6R 790tr (+0.12R/tr ±0.08) score +2.37 |
| ger40_h1_dual_ma_long_trend@v6 | +22.3R 89tr (+0.25R/tr ±0.30) score +1.39 n<100 | +88.4R 283tr (+0.31R/tr ±0.15) score +3.57 | +91.7R 477tr (+0.19R/tr ±0.11) score +3.03 | +119.5R 950tr (+0.13R/tr ±0.07) score +3.01 |
| ger40_h1_dual_ma_long_trend@v7 | +22.3R 89tr (+0.25R/tr ±0.30) score +1.39 n<100 | +88.4R 283tr (+0.31R/tr ±0.15) score +3.57 | +85.2R 300tr (+0.28R/tr ±0.14) score +3.35 | +92.1R 642tr (+0.14R/tr ±0.08) score +2.84 |
| gold_friday_calendar_long@v1 | +4.7R 49tr (+0.10R/tr ±0.16) score +0.99 n<100 | +12.8R 151tr (+0.08R/tr ±0.10) score +1.42 | +15.4R 254tr (+0.06R/tr ±0.07) score +1.34 | +29.5R 507tr (+0.06R/tr ±0.05) score +1.88 |
| gold_friday_calendar_long@v2 | +4.7R 49tr (+0.10R/tr ±0.16) score +0.99 n<100 | +12.6R 130tr (+0.10R/tr ±0.11) score +1.45 | +11.9R 138tr (+0.09R/tr ±0.11) score +1.35 | +13.6R 234tr (+0.06R/tr ±0.07) score +1.29 |
| gold_friday_calendar_long@v3 | +7.1R 36tr (+0.20R/tr ±0.18) score +1.74 n<100 | +17.3R 108tr (+0.16R/tr ±0.12) score +2.11 | +20.1R 184tr (+0.11R/tr ±0.09) score +1.92 | +31.0R 358tr (+0.09R/tr ±0.06) score +2.28 |
| gold_london_range_breakout_xauusd@v1 | -3.9R 24tr (-0.16R/tr ±0.29) score -0.92 n<100 | +4.5R 61tr (+0.07R/tr ±0.22) score +0.54 n<100 | +13.4R 91tr (+0.15R/tr ±0.19) score +1.24 n<100 | -5.2R 158tr (-0.03R/tr ±0.14) score -0.38 |
| gold_offcalendar_shock_absorption@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 |
| gold_propfirm_pm_mr@v1 | -3.7R 63tr (-0.06R/tr ±0.23) score -0.36 n<100 | +6.9R 203tr (+0.03R/tr ±0.13) score +0.40 | -6.9R 324tr (-0.02R/tr ±0.11) score -0.32 | -87.5R 667tr (-0.13R/tr ±0.07) score -2.80 |
| gold_turn_of_month@v1 | +6.4R 14tr (+0.46R/tr ±0.53) score +1.37 n<100 | +10.4R 45tr (+0.23R/tr ±0.28) score +1.34 n<100 | +15.0R 75tr (+0.20R/tr ±0.21) score +1.59 n<100 | +21.3R 150tr (+0.14R/tr ±0.14) score +1.65 |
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
| h_opex_week_long@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 |
| h_turnaround_tuesday@v1 | +5.8R 28tr (+0.21R/tr ±0.12) score +2.04 n<100 | +5.6R 85tr (+0.07R/tr ±0.10) score +0.89 n<100 | +17.6R 171tr (+0.10R/tr ±0.07) score +1.92 | +23.1R 350tr (+0.07R/tr ±0.05) score +1.81 |
| index_orb@v1 | +17.8R 172tr (+0.10R/tr ±0.24) score +0.70 | +60.7R 514tr (+0.12R/tr ±0.16) score +1.25 | +125.0R 868tr (+0.14R/tr ±0.12) score +1.94 | +251.7R 1687tr (+0.15R/tr ±0.09) score +2.72 |
| index_orb@v2 | +19.8R 170tr (+0.12R/tr ±0.25) score +0.78 | +65.9R 508tr (+0.13R/tr ±0.16) score +1.36 | +132.2R 860tr (+0.15R/tr ±0.12) score +2.06 | +259.9R 1676tr (+0.16R/tr ±0.09) score +2.81 |
| index_orb@v3 | +24.9R 170tr (+0.15R/tr ±0.25) score +0.97 | +66.7R 508tr (+0.13R/tr ±0.15) score +1.41 | +123.0R 860tr (+0.14R/tr ±0.12) score +1.98 | +238.1R 1675tr (+0.14R/tr ±0.09) score +2.66 |
| index_orb@v4 | +14.4R 170tr (+0.08R/tr ±0.23) score +0.61 | +56.9R 508tr (+0.11R/tr ±0.15) score +1.21 | +128.6R 860tr (+0.15R/tr ±0.12) score +2.04 | +256.6R 1676tr (+0.15R/tr ±0.09) score +2.82 |
| index_orb@v5 | +10.2R 132tr (+0.08R/tr ±0.26) score +0.48 | +66.4R 428tr (+0.16R/tr ±0.17) score +1.50 | +120.3R 628tr (+0.19R/tr ±0.14) score +2.19 | +247.6R 1116tr (+0.22R/tr ±0.11) score +3.21 |
| index_orb@v6 | +36.2R 76tr (+0.48R/tr ±0.41) score +1.90 n<100 | +89.7R 257tr (+0.35R/tr ±0.23) score +2.44 | +127.8R 400tr (+0.32R/tr ±0.18) score +2.84 | +229.2R 706tr (+0.32R/tr ±0.15) score +3.63 |
| index_orb@v7 | +41.4R 50tr (+0.83R/tr ±0.54) score +2.42 n<100 | +109.7R 160tr (+0.69R/tr ±0.33) score +3.34 | +157.0R 261tr (+0.60R/tr ±0.25) score +3.81 | +212.7R 464tr (+0.46R/tr ±0.19) score +3.91 |
| jp225_msci_review_close_short@v1 | -3.2R 3tr (-1.06R/tr ±0.02) score -1.74 n<100 | -8.9R 11tr (-0.81R/tr ±0.31) score -2.69 n<100 | -11.7R 19tr (-0.62R/tr ±0.31) score -2.67 n<100 | -17.4R 39tr (-0.44R/tr ±0.24) score -2.75 n<100 |
| keltner_breakout@v1 | -1.4R 554tr (-0.00R/tr ±0.07) score -0.04 | +109.0R 1641tr (+0.07R/tr ±0.05) score +1.84 | +106.0R 2660tr (+0.04R/tr ±0.04) score +1.46 | +131.1R 4926tr (+0.03R/tr ±0.03) score +1.33 ! |
| keltner_breakout@v10 | +59.5R 370tr (+0.16R/tr ±0.14) score +1.53 | +204.0R 1129tr (+0.18R/tr ±0.09) score +3.01 | +159.2R 1728tr (+0.09R/tr ±0.07) score +2.02 | +232.9R 3139tr (+0.07R/tr ±0.05) score +2.20 ! |
| keltner_breakout@v11 | +68.1R 152tr score +2.94 | +165.8R 533tr score +3.46 | +170.6R 617tr (+0.28R/tr ±0.12) score +3.41 | +248.0R 1145tr (+0.22R/tr ±0.09) score +3.71 ! |
| keltner_breakout@v12 | +51.7R 206tr (+0.25R/tr ±0.20) score +1.82 | +196.6R 711tr (+0.28R/tr ±0.11) score +3.64 | +186.3R 877tr (+0.21R/tr ±0.10) score +3.27 | +252.5R 1620tr (+0.16R/tr ±0.07) score +3.31 ! |
| keltner_breakout@v13 | +34.4R 224tr score +1.40 | +188.2R 837tr (+0.22R/tr ±0.10) score +3.24 | +193.6R 937tr (+0.21R/tr ±0.10) score +3.21 | +319.0R 1721tr (+0.19R/tr ±0.07) score +3.87 ! |
| keltner_breakout@v14 | +33.0R 223tr score +1.35 | +191.8R 824tr (+0.23R/tr ±0.10) score +3.31 | +211.6R 1009tr (+0.21R/tr ±0.09) score +3.42 | +328.5R 1695tr (+0.19R/tr ±0.07) score +4.02 ! |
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
| keltner_d1_trend@v5 | +23.3R 39tr (+0.60R/tr ±0.91) score +1.08 n<100 | +44.0R 141tr (+0.31R/tr ±0.32) score +1.54 | +58.7R 170tr (+0.35R/tr ±0.29) score +1.90 | +56.7R 299tr (+0.19R/tr ±0.19) score +1.62 ! |
| keltner_d1_trend@v6 | +11.0R 42tr (+0.26R/tr ±0.38) score +1.04 n<100 | +32.7R 129tr (+0.25R/tr ±0.20) score +1.89 | +24.7R 203tr (+0.12R/tr ±0.15) score +1.27 | +36.9R 375tr (+0.10R/tr ±0.13) score +1.15 ! |
| keltner_d1_trend@v7 | +55.6R 63tr (+0.88R/tr ±0.95) score +1.50 n<100 | +121.4R 207tr (+0.59R/tr ±0.41) score +2.23 | +161.0R 319tr (+0.50R/tr ±0.31) score +2.53 | +156.0R 602tr (+0.26R/tr ±0.20) score +2.06 ! |
| keltner_d1_trend@v8 | +78.5R 70tr (+1.12R/tr ±1.07) score +1.66 n<100 | +176.0R 217tr (+0.81R/tr ±0.48) score +2.59 | +216.6R 338tr (+0.64R/tr ±0.36) score +2.75 | +214.2R 651tr (+0.33R/tr ±0.22) score +2.29 ! |
| nas100_witching_day_short@v1 | +0.6R 4tr (+0.15R/tr ±0.39) score +0.67 n<100 | -0.0R 12tr (-0.00R/tr ±0.25) score -0.03 n<100 | +0.2R 20tr (+0.01R/tr ±0.20) score +0.09 n<100 | +4.2R 40tr (+0.11R/tr ±0.16) score +1.11 n<100 |
| opex_week_drift@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 |
| overnight_nasdaq_3down@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 |
| premarket_move_fade_us_index@v1 | +5.5R 40tr (+0.14R/tr ±0.25) score +0.74 n<100 | +8.5R 176tr (+0.05R/tr ±0.12) score +0.55 | +12.5R 393tr (+0.03R/tr ±0.08) score +0.54 | -1.7R 576tr (-0.00R/tr ±0.06) score -0.06 |
| rsi_breakout_above_70@v1 | +13.7R 375tr (+0.04R/tr ±0.09) score +0.53 | +46.9R 1148tr (+0.04R/tr ±0.06) score +0.91 | +120.8R 1914tr (+0.06R/tr ±0.04) score +1.85 | -55.3R 3774tr (-0.01R/tr ±0.03) score -0.61 |
| stagge_dax_turnaround@v1 | +4.4R 18tr (+0.24R/tr ±0.45) score +0.91 n<100 | +6.6R 46tr (+0.14R/tr ±0.24) score +0.97 n<100 | +13.0R 89tr (+0.15R/tr ±0.18) score +1.35 n<100 | +23.7R 182tr (+0.13R/tr ±0.12) score +1.82 |
| supertrend_ema200_trend@v1 | +26.8R 223tr (+0.12R/tr ±0.12) score +1.63 | +59.2R 639tr (+0.09R/tr ±0.07) score +2.08 | +40.2R 1004tr (+0.04R/tr ±0.05) score +1.20 | +84.3R 1754tr (+0.05R/tr ±0.05) score +1.61 ! |
| supertrend_ema200_trend@v10 | +53.0R 212tr (+0.25R/tr ±0.19) score +2.10 | +148.1R 579tr (+0.26R/tr ±0.12) score +3.39 | +168.7R 915tr (+0.18R/tr ±0.09) score +3.20 | +224.1R 1635tr (+0.14R/tr ±0.07) score +3.01 ! |
| supertrend_ema200_trend@v11 | +22.7R 91tr (+0.25R/tr ±0.26) score +1.56 n<100 | +78.4R 247tr (+0.32R/tr ±0.21) score +2.54 | +89.2R 381tr (+0.23R/tr ±0.15) score +2.62 | +143.6R 707tr (+0.20R/tr ±0.11) score +2.91 ! |
| supertrend_ema200_trend@v12 | +64.2R 176tr (+0.36R/tr ±0.19) score +2.94 | +115.7R 468tr (+0.25R/tr ±0.12) score +3.24 | +114.1R 672tr (+0.17R/tr ±0.09) score +2.85 | +202.4R 1114tr (+0.18R/tr ±0.08) score +3.36 ! |
| supertrend_ema200_trend@v13 | +69.0R 167tr (+0.41R/tr ±0.19) score +3.19 | +130.0R 436tr (+0.30R/tr ±0.13) score +3.70 | +139.8R 512tr (+0.27R/tr ±0.12) score +3.71 | +220.5R 815tr (+0.27R/tr ±0.11) score +3.94 ! |
| supertrend_ema200_trend@v14 | +55.7R 133tr (+0.42R/tr ±0.22) score +2.98 | +117.6R 398tr (+0.30R/tr ±0.13) score +3.52 | +120.3R 438tr (+0.27R/tr ±0.13) score +3.51 | +191.2R 717tr (+0.27R/tr ±0.11) score +3.70 ! |
| supertrend_ema200_trend@v15 | +52.4R 88tr (+0.60R/tr ±0.27) score +3.28 n<100 | +118.4R 231tr (+0.51R/tr ±0.19) score +4.14 | +126.2R 297tr (+0.42R/tr ±0.16) score +4.09 | +199.3R 440tr (+0.45R/tr ±0.16) score +4.32 ! |
| supertrend_ema200_trend@v2 | +29.1R 169tr (+0.17R/tr ±0.15) score +1.97 | +52.7R 471tr (+0.11R/tr ±0.08) score +2.19 | +61.2R 755tr (+0.08R/tr ±0.07) score +1.96 | +125.7R 1312tr (+0.10R/tr ±0.06) score +2.56 ! |
| supertrend_ema200_trend@v3 | +23.9R 108tr (+0.22R/tr ±0.26) score +1.09 | +35.0R 313tr (+0.11R/tr ±0.14) score +1.08 | +47.0R 493tr (+0.10R/tr ±0.12) score +1.14 | +65.0R 882tr (+0.07R/tr ±0.09) score +1.10 ! |
| supertrend_ema200_trend@v4 | +56.4R 169tr (+0.33R/tr ±0.24) score +2.35 | +98.9R 471tr (+0.21R/tr ±0.14) score +2.55 | +105.2R 755tr (+0.14R/tr ±0.11) score +2.12 | +223.3R 1312tr (+0.17R/tr ±0.09) score +2.86 ! |
| supertrend_ema200_trend@v5 | +32.6R 94tr (+0.35R/tr ±0.27) score +2.05 n<100 | +54.1R 274tr (+0.20R/tr ±0.18) score +1.83 | +44.6R 479tr (+0.09R/tr ±0.12) score +1.25 | +148.9R 845tr (+0.18R/tr ±0.12) score +2.24 ! |
| supertrend_ema200_trend@v6 | +56.0R 129tr (+0.43R/tr ±0.28) score +2.56 | +97.0R 368tr (+0.26R/tr ±0.16) score +2.75 | +95.3R 596tr (+0.16R/tr ±0.13) score +2.09 | +187.0R 1033tr (+0.18R/tr ±0.11) score +2.77 ! |
| supertrend_ema200_trend@v7 | +56.3R 169tr (+0.33R/tr ±0.24) score +2.34 | +99.6R 471tr (+0.21R/tr ±0.14) score +2.57 | +105.9R 755tr (+0.14R/tr ±0.11) score +2.13 | +224.7R 1312tr (+0.17R/tr ±0.09) score +2.87 ! |
| supertrend_ema200_trend@v8 | +54.7R 169tr (+0.32R/tr ±0.26) score +2.09 | +113.8R 471tr (+0.24R/tr ±0.16) score +2.56 | +120.0R 755tr (+0.16R/tr ±0.13) score +2.09 | +238.8R 1312tr (+0.18R/tr ±0.11) score +2.65 ! |
| supertrend_ema200_trend@v9 | +73.7R 276tr (+0.27R/tr ±0.14) score +2.97 | +133.1R 765tr (+0.17R/tr ±0.09) score +3.07 | +148.0R 1202tr (+0.12R/tr ±0.07) score +3.00 | +234.9R 2135tr (+0.11R/tr ±0.05) score +3.15 ! |
| tokyo_fix_gotobi@v1 | +42.0R 162tr (+0.26R/tr ±0.09) score +2.69 | +87.9R 492tr (+0.18R/tr ±0.05) score +3.33 | +134.9R 813tr (+0.17R/tr ±0.04) score +4.41 | +126.4R 1629tr (+0.08R/tr ±0.02) score +3.35 |
| tokyo_fix_gotobi@v2 | +20.9R 213tr (+0.10R/tr ±0.08) score +1.22 | +84.5R 639tr (+0.13R/tr ±0.05) score +2.83 | +150.3R 1071tr (+0.14R/tr ±0.03) score +4.19 | +293.9R 2139tr (+0.14R/tr ±0.10) score +1.79 |
| tokyo_fix_gotobi@v3 | +45.6R 174tr (+0.26R/tr ±0.08) score +2.90 | +93.8R 531tr (+0.18R/tr ±0.05) score +3.49 | +138.6R 873tr (+0.16R/tr ±0.04) score +4.37 | +135.3R 1755tr (+0.08R/tr ±0.02) score +3.46 |
| tokyo_fix_gotobi@v4 | +20.5R 162tr (+0.13R/tr ±0.09) score +1.39 | +67.3R 492tr (+0.14R/tr ±0.06) score +2.32 | +102.9R 813tr (+0.13R/tr ±0.04) score +3.04 | +107.5R 1629tr (+0.07R/tr ±0.03) score +2.47 |
| tokyo_fix_gotobi@v5 | +28.8R 162tr (+0.18R/tr ±0.06) score +2.76 | +64.0R 492tr (+0.13R/tr ±0.03) score +3.63 | +94.6R 813tr (+0.12R/tr ±0.02) score +4.60 | +95.4R 1629tr (+0.06R/tr ±0.02) score +3.79 |
| tokyo_fix_gotobi_fade@v1 | +52.1R 232tr (+0.22R/tr ±0.07) score +2.64 | +125.5R 708tr (+0.18R/tr ±0.04) score +3.41 | +195.8R 1164tr (+0.17R/tr ±0.03) score +4.51 | +213.8R 2340tr (+0.09R/tr ±0.02) score +4.04 |
| trend_filter_200dma_h4@v1 | +0.0R 3tr (+0.01R/tr ±0.12) score +0.15 n<100 | +0.5R 10tr (+0.05R/tr ±0.13) score +0.63 n<100 | -0.2R 28tr (-0.01R/tr ±0.05) score -0.25 n<100 | +0.1R 48tr (+0.00R/tr ±0.04) score +0.07 n<100 |
| turnaround_tuesday_us500@v1 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 | +0.0R 0tr n<100 |
| us_index_preopen_high_opening_drive@v1 | +28.4R 98tr (+0.29R/tr ±0.30) score +1.60 n<100 | +61.2R 281tr (+0.22R/tr ±0.16) score +2.21 | +80.8R 473tr (+0.17R/tr ±0.12) score +2.29 | +77.5R 1032tr (+0.08R/tr ±0.07) score +1.85 |
| usdjpy_h1_donchian_engine@v1 | +27.5R 63tr (+0.44R/tr ±0.43) score +1.64 n<100 | +61.0R 197tr (+0.31R/tr ±0.24) score +2.15 | +143.7R 332tr (+0.43R/tr ±0.19) score +3.64 | +187.9R 638tr (+0.29R/tr ±0.14) score +3.49 |
| usdjpy_spx_selloff_rebound@v1 | +11.8R 59tr (+0.20R/tr ±0.29) score +1.13 n<100 | +22.3R 179tr (+0.12R/tr ±0.16) score +1.27 | +19.5R 311tr (+0.06R/tr ±0.12) score +0.87 | +42.8R 593tr (+0.07R/tr ±0.09) score +1.36 |
| w52wh_long@v1 | +3.9R 45tr (+0.09R/tr ±0.23) score +0.59 n<100 | +8.7R 85tr (+0.10R/tr ±0.16) score +1.02 n<100 | +13.7R 105tr (+0.13R/tr ±0.14) score +1.50 | +18.9R 227tr (+0.08R/tr ±0.09) score +1.43 |
| xauusd_friday_drift_long@v1 | +18.4R 50tr (+0.37R/tr ±0.54) score +1.11 n<100 | +35.2R 152tr (+0.23R/tr ±0.33) score +1.14 | +53.9R 253tr (+0.21R/tr ±0.26) score +1.35 | +60.1R 507tr (+0.12R/tr ±0.17) score +1.12 |
| xauusd_h4_breakout_ema@v1 | +23.8R 43tr (+0.55R/tr ±0.36) score +2.35 n<100 | +43.4R 114tr (+0.38R/tr ±0.22) score +2.76 | +45.7R 168tr (+0.27R/tr ±0.18) score +2.50 | +32.6R 325tr (+0.10R/tr ±0.13) score +1.32 |
| xauusd_h4_breakout_ema@v2 | +23.8R 43tr (+0.55R/tr ±0.36) score +2.35 n<100 | +43.4R 114tr (+0.38R/tr ±0.22) score +2.76 | +46.6R 142tr (+0.33R/tr ±0.19) score +2.73 | +40.9R 241tr (+0.17R/tr ±0.15) score +1.91 |
| xauusd_h4_breakout_ema@v3 | +23.8R 43tr (+0.55R/tr ±0.36) score +2.35 n<100 | +48.4R 106tr (+0.46R/tr ±0.23) score +3.14 | +46.2R 111tr (+0.42R/tr ±0.22) score +2.94 | +47.5R 178tr (+0.27R/tr ±0.17) score +2.51 |
| xauusd_h4_breakout_ema@v4 | +24.4R 55tr (+0.44R/tr ±0.27) score +2.70 n<100 | +55.2R 129tr (+0.43R/tr ±0.17) score +3.97 | +57.6R 134tr (+0.43R/tr ±0.17) score +4.00 | +60.1R 212tr (+0.28R/tr ±0.14) score +3.37 |
| xauusd_h4_donchian@v1 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.78 n<100 | +52.3R 103tr (+0.51R/tr ±0.24) score +3.34 | +49.5R 156tr (+0.32R/tr ±0.19) score +2.71 | +40.7R 291tr (+0.14R/tr ±0.14) score +1.69 |
| xauusd_h4_donchian@v2 | +16.2R 25tr (+0.65R/tr ±0.50) score +2.02 n<100 | +31.3R 77tr (+0.41R/tr ±0.28) score +2.33 n<100 | +29.7R 116tr (+0.26R/tr ±0.22) score +1.88 | +26.7R 218tr (+0.12R/tr ±0.16) score +1.28 |
| xauusd_h4_donchian@v3 | +21.5R 24tr (+0.89R/tr ±0.73) score +1.91 n<100 | +36.6R 72tr (+0.51R/tr ±0.42) score +1.95 n<100 | +23.7R 118tr (+0.20R/tr ±0.29) score +1.14 | +33.6R 224tr (+0.15R/tr ±0.22) score +1.12 |
| xauusd_h4_donchian@v4 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.78 n<100 | +52.3R 103tr (+0.51R/tr ±0.24) score +3.34 | +49.5R 156tr (+0.32R/tr ±0.19) score +2.71 | +40.7R 291tr (+0.14R/tr ±0.14) score +1.69 |
| xauusd_h4_donchian@v5 | +23.3R 40tr (+0.58R/tr ±0.35) score +2.59 n<100 | +52.8R 105tr (+0.50R/tr ±0.21) score +3.68 | +43.3R 160tr (+0.27R/tr ±0.17) score +2.58 | +45.4R 301tr (+0.15R/tr ±0.12) score +2.05 |
| xauusd_h4_donchian@v6 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.77 n<100 | +52.3R 103tr (+0.51R/tr ±0.24) score +3.34 | +52.2R 131tr (+0.40R/tr ±0.21) score +3.07 | +41.8R 215tr (+0.19R/tr ±0.16) score +2.00 |
| xauusd_h4_donchian@v7 | +27.1R 39tr (+0.70R/tr ±0.38) score +2.77 n<100 | +54.8R 95tr (+0.58R/tr ±0.25) score +3.61 n<100 | +52.6R 100tr (+0.53R/tr ±0.24) score +3.40 | +49.9R 160tr (+0.31R/tr ±0.19) score +2.69 |
| xauusd_h4_donchian@v8 | +29.2R 46tr (+0.63R/tr ±0.28) score +3.38 n<100 | +56.8R 112tr (+0.51R/tr ±0.19) score +4.25 | +59.1R 117tr (+0.51R/tr ±0.18) score +4.26 | +64.7R 189tr (+0.34R/tr ±0.15) score +3.74 |
| xauusd_horizon_coil_breakout@v1 | +4.1R 6tr (+0.69R/tr ±0.65) score +1.51 n<100 | +4.3R 10tr (+0.43R/tr ±0.55) score +1.24 n<100 | +0.3R 17tr (+0.02R/tr ±0.45) score +0.08 n<100 | +6.4R 31tr (+0.21R/tr ±0.46) score +0.75 n<100 |
| xauusd_vol_band_breakout@v1 | +14.2R 254tr (+0.06R/tr ±0.14) score +0.70 | +22.2R 772tr (+0.03R/tr ±0.08) score +0.64 | +0.3R 1299tr (+0.00R/tr ±0.06) score +0.01 | -32.4R 2543tr (-0.01R/tr ±0.04) score -0.51 |
| xrp_d1_bb_breakout_wide@v1 | +3.3R 36tr (+0.09R/tr ±0.17) score +0.88 n<100 | +32.4R 111tr (+0.29R/tr ±0.34) score +1.39 ! | +39.2R 154tr (+0.25R/tr ±0.26) score +1.62 ! | +57.7R 235tr (+0.25R/tr ±0.20) score +1.97 ! |
| xrp_d1_bb_breakout_wide@v2 | +10.4R 38tr (+0.27R/tr ±0.53) score +0.82 n<100 | +116.5R 115tr (+1.01R/tr ±1.15) score +1.44 ! | +126.3R 160tr (+0.79R/tr ±0.85) score +1.51 ! | +169.0R 249tr (+0.68R/tr ±0.60) score +1.83 ! |

## Costs: the old cost model next to v3
Per period: the cells measured under an older cost model (`costs_v` in brackets): their pooled mean R per trade and trades then, and the same cells under costs v3 (`k/m` = redone of them; 5Y/10Y cells the new 3Y result finds not promising run again last, in the Lab's free time).

| strategy | 1Y | 3Y | 5Y | 10Y |
|---|---|---|---|---|
| index_orb@v1 | v2 +0.104R/tr n=172 → +0.104R/tr n=172 1/1 | v2 +0.118R/tr n=514 → +0.118R/tr n=514 1/1 | v2 +0.144R/tr n=868 → +0.144R/tr n=868 1/1 | v2 +0.150R/tr n=1687 → +0.149R/tr n=1687 1/1 |
| index_orb@v2 | v2 +0.117R/tr n=170 → +0.117R/tr n=170 1/1 | v2 +0.130R/tr n=508 → +0.130R/tr n=508 1/1 | v2 +0.154R/tr n=860 → +0.154R/tr n=860 1/1 | v2 +0.155R/tr n=1676 → +0.155R/tr n=1676 1/1 |
| supertrend_ema200_trend@v1 | v2 +0.118R/tr n=223 → +0.120R/tr n=223 4/4 | v2 +0.089R/tr n=639 → +0.093R/tr n=639 4/4 | v2 +0.036R/tr n=1004 → +0.040R/tr n=1004 4/4 | v2 +0.040R/tr n=1754 → +0.048R/tr n=1754 4/4 |
| supertrend_ema200_trend@v2 | v2 +0.170R/tr n=169 → +0.172R/tr n=169 4/4 | v2 +0.108R/tr n=471 → +0.112R/tr n=471 4/4 | v2 +0.077R/tr n=755 → +0.081R/tr n=755 4/4 | v2 +0.087R/tr n=1312 → +0.096R/tr n=1312 4/4 |
| supertrend_ema200_trend@v3 | v2 +0.220R/tr n=108 → +0.222R/tr n=108 4/4 | v2 +0.109R/tr n=313 → +0.112R/tr n=313 4/4 | v2 +0.092R/tr n=493 → +0.095R/tr n=493 4/4 | v2 +0.067R/tr n=882 → +0.074R/tr n=882 4/4 |
| w52wh_long@v1 | v2 +0.087R/tr n=45 → +0.087R/tr n=45 3/3 | v2 +0.102R/tr n=85 → +0.102R/tr n=85 3/3 | v2 +0.131R/tr n=105 → +0.131R/tr n=105 3/3 | v2 +0.085R/tr n=227 → +0.083R/tr n=227 3/3 |
| xauusd_h4_breakout_ema@v1 | v2 +0.553R/tr n=43 → +0.554R/tr n=43 1/1 | v2 +0.380R/tr n=114 → +0.381R/tr n=114 1/1 | v2 +0.271R/tr n=168 → +0.272R/tr n=168 1/1 | v2 +0.100R/tr n=325 → +0.100R/tr n=325 1/1 |
| xauusd_h4_donchian@v1 | v2 +0.694R/tr n=39 → +0.695R/tr n=39 1/1 | v2 +0.507R/tr n=103 → +0.507R/tr n=103 1/1 | v2 +0.317R/tr n=156 → +0.318R/tr n=156 1/1 | v2 +0.139R/tr n=291 → +0.140R/tr n=291 1/1 |

5Y/10Y re-gated on the new 3Y result: 2 newly last in the queue (they ran under the old costs), 0 newly promising (they never ran), 0 still held
Newly last in the queue:
- supertrend_ema200_trend@v3|BTCUSD|H1: 3Y -0.153R/tr n=102 → -0.150R/tr n=102
- w52wh_long@v1|NAS100|H4: 3Y -0.104R/tr n=29 → -0.106R/tr n=29

Data warnings (months without bars or thin ones):
- crude_oil_ma_reversion@v1|XTIUSD|H4|10Y: 14 of 120 months without bars (2016-05 .. 2017-06); 1 thin months (2017-07)
- crypto_donchian_trend@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v2|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v2|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v3|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v3|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- crypto_donchian_trend@v4|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- crypto_donchian_trend@v4|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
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
- keltner_breakout@v14|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_breakout@v14|XTIUSD|H1|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
- keltner_breakout@v14|XTIUSD|H4|10Y: 15 of 120 months without bars (2016-04 .. 2017-06); 1 thin months (2017-07)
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
- keltner_d1_trend@v5|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v5|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v6|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v6|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v7|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v7|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- keltner_d1_trend@v8|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- keltner_d1_trend@v8|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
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
- supertrend_ema200_trend@v15|BTCUSD|H1|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- supertrend_ema200_trend@v15|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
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
- xrp_d1_bb_breakout_wide@v1|XMRUSD|H4|3Y: 20 of 36 months without bars (2023-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|SOLUSD|H4|5Y: 11 of 60 months without bars (2021-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|XMRUSD|H4|5Y: 44 of 60 months without bars (2021-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v1|BTCUSD|H4|10Y: 14 of 120 months without bars (2016-04 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v1|ETHUSD|H4|10Y: 17 of 120 months without bars (2016-04 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v1|XRPUSD|H4|10Y: 1 of 120 months without bars (2016-04); 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v1|SOLUSD|H4|10Y: 71 of 120 months without bars (2016-04 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v1|XMRUSD|H4|10Y: 104 of 120 months without bars (2016-04 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|XMRUSD|H4|3Y: 19 of 36 months without bars (2023-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|SOLUSD|H4|5Y: 10 of 60 months without bars (2021-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|XMRUSD|H4|5Y: 43 of 60 months without bars (2021-05 .. 2024-11)
- xrp_d1_bb_breakout_wide@v2|BTCUSD|H4|10Y: 13 of 120 months without bars (2016-05 .. 2017-05); 1 thin months (2017-06)
- xrp_d1_bb_breakout_wide@v2|ETHUSD|H4|10Y: 16 of 120 months without bars (2016-05 .. 2017-08); 2 thin months (2017-09, 2018-10)
- xrp_d1_bb_breakout_wide@v2|XRPUSD|H4|10Y: 54 thin months (2016-05, 2016-06, 2016-07, 2016-08 ...)
- xrp_d1_bb_breakout_wide@v2|SOLUSD|H4|10Y: 70 of 120 months without bars (2016-05 .. 2022-02); 1 thin months (2022-03)
- xrp_d1_bb_breakout_wide@v2|XMRUSD|H4|10Y: 103 of 120 months without bars (2016-05 .. 2024-11)
