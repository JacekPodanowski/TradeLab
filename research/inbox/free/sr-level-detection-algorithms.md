# sr-level-detection-algorithms
Searched: GitHub API (search + trees + raw source), web papers + TradingView. Result: 5 items. Blocked or empty sites: none (2 raw 404s: sup_res_finder main→master ok, pytrendline main→master ok, pymarket swings.py→helper.py ok).

## 1 · RULE · Fractal(2,2) pivots + mean-range merge (TDS classic)
**Rules:** Pivot high/low = beats 2 bars each side with 2-bar confirmation (isSupport: Low[i]<Low[i±1], Low[i±1]<Low[i±2]; mirror for highs). Scan all bars. Merge: keep level only if no kept level within s=mean(High-Low) over lookback; level price = pivot extreme; touches = pivots in zone (code keeps 1 point per zone, no recount).
**Source:** TowardsDataScience "Detection of price support and resistance" via https://github.com/Reed-Schimmel/support_resistance_finder (file sup_res_finder.py, read raw; licence unknown/none stated).
**Evidence:** No backtest, no trades, no costs in repo. Method only. Underlying article is illustrative chart only.
**Critique:** 2+2 fractal lags 2 bars; s=mean range is not volatility-scaled (breaks across regimes/symbols vs our 0.25 ATR). Single-pass greedy merge is order-dependent; keeps first level, drops later equals. No break/flip/expiry rule at all.
**Survives costs?** Unknown; detection only, no edge claimed. Cheap baseline.
**Next step:** Test as v1 challenger: same 300-bar window, fractal(2,2) vs our fractal(5,5), tolerance s vs 0.25 ATR; measure level count, hold rate, bounce-within-N-bars.

## 2 · RULE · Percent-threshold clustering + score/volume (vanilla/KMeans/DBSCAN)
**Rules:** Born: 1-bar pivots (center>both neighbours). Merged: pairwise |p1-p2|/p1*100 ≤ cluster_threshold (default 1.0). Support from lows, resistance from highs, then unify pass merges S/R within same threshold (level=max pivot, zone=[min,max], score=sum touches, volume=sum). KMeans variant: n_clusters=9 preset; DBSCAN: eps=1000, min_samples=1 (BTC-scale absolute, not portable).
**Source:** https://github.com/pablobrocal/pkg-support-resistance (MIT; read vanilla_algo.py raw + README example).
**Evidence:** Doc example on BTC only: 9 levels, top score 91/67 touches; no period, bar count, trade stats, costs, or OOS. Cython mirror exists (+13% perf claim, unverified).
**Critique:** 1-bar pivots = noise on M1; 1% fixed threshold ≈ 10× wider than our 0.25 ATR on FX (smears shelves); KMeans manufactures k levels regardless of chart (LuxAlgo critique); DBSCAN eps in price units unusable cross-symbol. No break/expiry.
**Survives costs?** Unknown; no PnL. Reuse code, not thresholds.
**Next step:** Port vanilla merge with threshold swept 0.1–1.0% + ATR-scaled variant (0.1–0.5 ATR); compare zone count/stability vs our 0.25 ATR; test score=touches and volume-weighted score as bounce filter.

## 3 · RULE · ATR zone engine: auto-tuned tolerance, close-confirmed break+flip, timed expiry with veto
**Rules:** Born: ta.pivothigh/low strength 5 (default), lookback 200 (20–1000). Merged: greedy sort-and-merge within tol; Manual tol=1.0×ATR(14) or 0.5%; Auto mode binary-searches tol in 0.1–8×ATR (≤15 iters) to converge to target 5 zones (±1), cap 8. Touch = bar high-low overlaps zone; bounce = close moves away from mid vs prior close. Broken: close ≥2.0×ATR beyond edge (wick poke ignored) → prune; role-flip variant: broken resistance→support and vice versa, keeping pre/post touch counts. Expires: 300-bar lifespan (timeframe table), vetoed if price within 0.5% (extends to current bar). Touch separation variant: min/max bars between touches.
**Source:** TradingView "Trend Zone Dashboard [PhenLabs]" + "ZigZag + Support/Resistance" + "Support and Resistance Zones [NJ]" descriptions (read via search snippets/pages); MT4 https://github.com/capitafix/Price-Action-Zones-Indicator (ExtDepth 7/Deviation 3/Backstep 4, MergeATR 0.8, MinTouches 2, BarsMax 168; licence not verified, treat as unknown).
**Evidence:** No trades/costs/OOS on any of these; PhenLabs reports bounce-rate column per zone but no aggregate. Engineering only.
**Critique:** Auto-tune-to-5-zones guarantees exactly 5 levels even on trendless charts (same KMeans flaw); 2.0×ATR break + 300-bar expiry are defaults without data. Confirmation delay undisclosed (pivots need right-side bars).
**Survives costs?** Unknown. The break/flip/expiry block is the part to lift: it answers "when level dies" which our v1 lacks.
**Next step:** A/B our v1 + this lifecycle: break=close beyond zone+0.25–2.0×ATR sweep, expiry 100/300/never, flip vs prune; metric = bounce rate before break and stop-run after break on XAUUSD/EURUSD M15–H1.

## 4 · FORMATION · ZigZag SHSLDA + span-merge levels, distance-to-level as signal
**Rules:** Born: ZigZag swings via Depth/Deviation/Backstep (SHSLDA). Candidate level when 2 endpoints (or endpoint↔existing level) within span% price distance; level price = mean of connected endpoints; track touch count + bars since latest endpoint. Only validated (≥2-touch) levels used; features = distance(entry→nearest support), distance(entry→nearest resistance). Reversal threshold variant (ZigZagCore lib): pivot confirms only after >thr (ATR/price-units) beyond prior extreme.
**Source:** MDPI Mathematics 2022 "Support Resistance Levels towards Profitability" (https://www.mdpi.com/2227-7390/10/20/3888, read abstract+method snippets); TradingView ZigZagCore library (threshold engine, stale-bar + break-switch options).
**Evidence:** 8 FX pairs, ML with SR-distance features +65% aggregate profitability vs same model without; precision/F1 statistically different; no trade count, costs, or OOS split given in what was read. ZigZag retains shared attention (deterministic, widely watched) per authors.
**Critique:** No Depth/Deviation/Backstep/span values quoted in accessible text (need full paper); +65% is model-relative, not tradable PnL; no costs. ZigZag repaints by construction (needs right-side reversal to confirm).
**Survives costs?** Unlikely as entry alone; distance-to-level as filter is the testable piece.
**Next step:** Implement span-merge on ZigZag(Depth 12/Dev 5/Backstep 3iki) with span sweep 0.1–0.5%; test bounce rate at validated levels and distance-to-level as veto for sr_trend_bounce/sr_multi_touch_bounce entries.

## 5 · RULE · Body-anchored wave zones + 0.3×ATR double rule (pystructure) / scored trendlines (pytrendline)
**Rules:** pymarket-structure (MIT, read helper.py): waves cut by TSI-histogram sign flips (max 200 retained); zone body = anchor candle body (min/max open-close of lowest-close/highest-close in wave); wick range = wick extreme→body edge for stops. Merge: bodies overlap → same zone; double-top/bottom if wick extremes within 0.3×ATR at anchor bar (fallback 0.4% of price) AND no intervening wave undercuts (made_lower_low/high_between), proximity 2 waves back. pytrendline (MIT, read detect.py): pivots via separation 0.2×avgRange + grouping 0.1×avgRange; trendline needs ≥3 points within 0.06×avgRange; breakout = 0.08×avgRange through; duplicates merged in (slope,last-price) space; score=(avgRange/meanErr)×2.5^num_points.
**Source:** https://github.com/fortunato/pymarket-structure (MIT) + https://github.com/ednunezg/pytrendline (MIT, DEFAULT_CONFIG).
**Evidence:** pystructure: TSI-cross 4h BTC/ETH/SOL/XRP/LTC 360d in −14.91% market, MS filter blocked 44 entries, ~2× profit, −4pp DD (repo refs/, costs unknown, read summary only). pytrendline: no performance, geometry only.
**Critique:** TSI-wave birth is momentum-gated (misses flat shelves our pivots catch); 0.3×ATR double tol is tight vs our 0.25 ATR merge — complementary, not replacement. pytrendline O(N²) pivot pairs + slope caps = slow on M1×300 bars; score explodes via 2.5^n.
**Survives costs?** pystructure filter cut losers but costs unmodelled; treat as filter hypothesis.
**Next step:** Add double-rule as strength score on our zones (double if second pivot within 0.3×ATR, no lower-low between) and wick-range stops; test double vs single bounce rate; cap pytrendline to diagonal use only (ignore for horizontal v1).

## Good places for future searches
- https://github.com/laclance/go-sr (Apache-2.0): deterministic no-lookahead S/R for backtests — check its confirmation/expiry vs our fill timing.
- https://www.luxalgo.com/library/concept/level-clustering-algorithms/: best taxonomy (merge vs k-means vs KDE/bandwidth, ATR-scaled tol, recency×timeframe scoring).
- https://github.com/giovannibrusco/nq-intraday-breakout (from researcher.md): reuse its fill/session/bias-audit checklist when scoring bounce rates above.
- https://www.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.html (Osler 2000 — NEW numbers vs known.md): published S/R bounce 60.8% vs 56.2% arbitrary (+4–5.6pp, 15-min, 0.01% tolerance, 1996–98, lasts ~5 days) — our base-rate prior for tests 1–5.
- https://github.com/capitafix/Price-Action-Zones-Indicator: verify licence + read swing-merge source (ExtDepth/Backstep + MergeATR zone-width ladder).
