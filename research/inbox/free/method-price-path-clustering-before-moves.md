# method-price-path-clustering-before-moves
Searched: GitHub (neurotrader888, stumpy, rutvikbarbhai) + raw source, forge.mql5.io (Ozzman45/Warrior_EA trees and raw files), arXiv (2107.00066), the Naik & Naik SRV paper (PDF, 18 pp), MDPI/VALMOD matrix-profile pages. Result: 5 items. Blocked or empty sites: sciencedirect.com (paywall — PIP+DTW EMH paper not read), SSRN / oup / wiley / tandf (403), Warrior_EA has no LICENSE file.

## 1 · LEAD · Supervised path-descriptor k-means (Warrior_EA "pattern mining v2"): the strongest design here, on our instruments, but no results published
**Rules:** per bar build a 96-bar descriptor: the last 24 bars at 1-bar resolution (log-return / ATR) then the prior 72 bars collapsed into 12×6-bar bins = 36 path features — price=(close_bin − close_now)/ATR, range=(high−low)/ATR, volume=tickvol/mean(tickvol,100), plus hour/dow sin/cos — every feature divided by ATR(100). Then z-score each feature over the sample, PCA, MiniBatchKMeans (Euclidean), K=80 (v1) / 120 (v2). Fit on A≤2015, select on B=2016–2018 (require n≥300 and mean net R>0 in A AND B), test once on C=2019–2024, ≥2025 sealed; each candidate is judged against a volatility-matched random control. Variants: V1 TP12/SL4/hold96, V2 6/3/48, V3 4/2/24 (× ATR(100)). Symbols EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, XAUUSD, XAGUSD, SP500, UK100, H1.
**Source:** Ozzman45, Warrior_EA, research/pattern_mining2.py + discover.py — https://forge.mql5.io/Ozzman45/Warrior_EA
**Evidence:** Pre-registered (plan written before results). The repo tree contains NO committed pattern-mining results; its only results file (`AFML_RESULTS.md`) is an unrelated meta-labelling campaign. So: method only — no trades, no PnL. Scheme is more rigorous than anything else in this topic (our exact instruments, vol-matched control, sealed years).
**Critique:** no numbers at all; K up to 120 clusters × 3 variants × 9 symbols is a huge search needing a search-wide correction; PCA hides which path feature carries the signal; CFD tick volume is broker-dependent and can be dead.
**Survives costs?** Unknown — no cost model stated and no trades. H1 with 48/24-bar holds and ATR stops is cost-plausible, but unproven.
**Next step:** the valuable move is to obtain the author's committed selection/C-period net-R-vs-control results. TradeLab cannot express the method (needs PCA+k-means); it could only test a single hand-picked pattern as a plain formation.
**File:** none — engine has no PCA / k-means / nearest-centroid (brief/how.md).

## 2 · FORMATION · Momentum families: after a "noise" 5-day return vector the next 5 days tend down; after a strong down-run the down-run persists
**Rules:** a "sequential return vector" (SRV) = 5 consecutive daily returns (market-adjusted vs S&P 500 for GBTC, plain for ETFs). K-means with k=4 gives four families. Published GBTC centres (×10⁻²): C1 upward (+0.20, +3.97, +9.86, −1.68, +4.26), C2 W-shaped (+2.42, −5.43, +2.91, +0.04, −4.10), C3 noise/zero-sum (+2.54, +2.18, −4.40, +2.41, −1.60), C4 downward (−3.59, −1.25, −1.11, −2.96, +2.09). Claim: the next family is not uniform given the current one — row C3 (noise) → C4 (down) 42.86%, C3→C1 0.00% (χ² p=0.04); row C4 → C3/C4 40.91% / 36.36% (p=0.08). Directionality: the more an SRV points to "perfect negative", the more positively the next SRV's direction correlates (down-momentum persists ~5 days). Trade rule as written: classify SRV at t, read the transition matrix, take the most likely family at t+1 (skip noise → second choice); short the next 5 days if that family's net return is negative, else long.
**Source:** Eesh Naik, Som Naik, "Momentum Families through Clustering of Sequential Financial Returns", Columbia University, 2025 — https://eeshnaik.com/SRVpaper.pdf
**Evidence:** GBTC daily 2021-01-01..2024-12-13 (S&P-500-adjusted); USO/WEAT/CORN/GLD/SOYB daily 2022-02-01..2025-02-01. K-means fitted on the first 70%, traded on the last 30% (out-of-sample). Reported to beat buy-and-hold and AR(1) by chart (GBTC and the other assets); NO numeric return, PF, trade count or cost anywhere — plots only. Transition rows have n=6–23. GLD is in the set (gold). No code released.
**Critique:** charts not numbers; no costs; ~5 years daily with n=6–23 per transition cell (very wide CIs); k and SRV length hand-picked; the transition matrix is estimated on the same 70% used to trade; the "noise → second choice" tie-break is arbitrary.
**Survives costs?** Daily, 5-bar holds, ETFs → low turnover, so a real effect could survive; but the effect is unquantified and the sample tiny. Cannot be run as written on our symbols (no daily ETF series; our gold is the XAUUSD CFD).
**Next step:** TradeLab should test this transition rule on D1 context → H4 entries (SRV = 5 daily returns, k-means) — but the engine cannot cluster, so it stays a lead.
**File:** none — missing vocabulary: k-means / nearest-centroid (brief/how.md).

## 3 · LEAD · PIP pattern miner: perceptually-important-point shapes, z-normalised, k-means, permutation-tested (MIT code)
**Rules:** take a 24-bar H1 close window, reduce it to 5 "perceptually important points" (find_pips, perpendicular-distance measure), z-score the 5-point pattern, drop duplicates, z-score again, K-means; K is chosen automatically by silhouette over K=5..40 (pyclustering KMEANS). Each cluster is traded long or short for 6 bars if its mean Martin ratio is favourable. Chance test: shuffle the return series and rerun the whole pipeline 100 times (`n_reps=100`, ~1 hour), then compare the best cluster's Martin ratio to the permutation distribution.
**Source:** neurotrader888, TechnicalAnalysisAutomation (MIT) — https://github.com/neurotrader888/TechnicalAnalysisAutomation (pip_pattern_miner.py, perceptually_important.py)
**Evidence:** BTCUSDT H1 2018–2020 (README runs on a local CSV filtered to before 2020-01-01). The repo commits NO performance number and no costs. README pins numpy==1.23.1.
**Critique:** one bull-heavy crypto window; the permutation shuffles returns iid, which destroys vol clustering → optimistic null; silhouette over 26 values × K-means is a big search; Martin ratio is unbounded / outlier-sensitive; no OOS split or hold-out.
**Survives costs?** Unproven — H1, 6-bar holds, zero cost model; PIPs also discard intrabar high/low.
**Next step:** MIT, so reusable: lift find_pips + z-normalisation, but validate with a bar-preserving shuffle and full CFD costs. Not expressible in the engine.
**File:** none — engine has no PIP / k-means.

## 4 · LEAD · Matrix-profile motif discovery (STUMPY): recurring normalised subsequences; recurrence proven, forecast untested
**Rules:** a matrix profile (STOMP/STUMP) computes, for every length-m subsequence, the z-normalised Euclidean distance to its nearest neighbour; the global minimum = the recurring "motif", the maximum = a "discord". Tuning finds shorter m (≈13–20) suits financial series; motifs/discords are reported for S&P 500 and GBP/USD. No entry/exit is defined.
**Source:** TDAmeritrade/stumpy (MIT) — https://github.com/TDAmeritrade/stumpy ; "Financial Time Series Motif Discovery" (MDPI); VALMOD motif evaluation on GBP/USD (Springer); rutvikbarbhai/Time-Series-Pattern-Mining-Using-TSFresh (STUMPY + tsfresh + DTW thesis) — https://github.com/rutvikbarbhai/Time-Series-Pattern-Mining-Using-TSFresh
**Evidence:** STUMPY is tested/documented but publishes no trading results; the MDPI and VALMOD work measure motif-matching quality, not PnL; no OOS trade test, no costs anywhere.
**Critique:** a motif states recurrence, not direction; z-normalisation ignores amplitude; choosing m is a search; no economic test exists.
**Survives costs?** Untested; recurrence ≠ edge.
**Next step:** use as a labelling tool only; any trade rule needs its own OOS + cost test. Engine has no matrix profile.
**File:** none.

## 5 · LEAD · Path-signature market-regime classification (theoretical clustering of paths, no trading result)
**Rules:** encode a price path into its path signature (iterated integrals of the increments), which gives a metric under which "separated regimes" become "clustered points"; cluster the signatures to label regimes, then trade the regime. The paper is the metric/clustering construction only.
**Source:** Paul Bilokon, Antoine Jacquier, Conor McIndoe, "Market regime classification with signatures" — https://arxiv.org/abs/2107.00066
**Evidence:** 14 pages, 16 figures; methodology + examples, no backtest, no PnL, no costs, no code link.
**Critique:** pure method; the signature metric is far from the engine; no economic evidence.
**Survives costs?** Not applicable yet.
**Next step:** none for TradeLab now; watch for a paper that trades signature-clustered regimes with costs.
**File:** none.

## Good places for future searches
- https://forge.mql5.io/Ozzman45/Warrior_EA — pre-registered descriptor clustering on our instruments; chase the results / commit history.
- https://github.com/neurotrader888/TechnicalAnalysisAutomation — MIT PIP extraction + clustering pipeline; reusable primitives.
- https://github.com/TDAmeritrade/stumpy — MIT matrix profile; motif labelling.
- https://eeshnaik.com/SRVpaper.pdf — explicit SRV centres + transition matrix (daily), incl. gold ETF.
- https://arxiv.org/abs/2107.00066 — path-signature regime metric.
- https://github.com/rutvikbarbhai/Time-Series-Pattern-Mining-Using-TSFresh — STUMPY + tsfresh + DTW thesis.
