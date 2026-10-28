# strong-year-trend-gate-time-series-momentum-evidence-2
Searched: CME "Demystifying Time-Series Momentum" PDF (opened), arXiv Lempérière 2014 (opened), plus search snippets (ScienceDirect volatility scaling, SSRN crypto TSMOM). Result: 5 items. Blocked: SSRN PDF (Cloudflare), ScienceDirect full text not opened.

## 1 · NOT-TO-TRADE · Strong 12-month trend gate (|t-stat|>1) does not beat plain sign TSMOM out of sample
**Rules:** Gate: only take a trend trade when the trailing 12-month return divided by its standard error (Newey-West t-statistic of daily log returns) exceeds 1 in absolute value; otherwise scale exposure down.
**Source:** Baltas & Kosowski, "Demystifying Time-Series Momentum Strategies", CME Group Education, 2017 (PDF opened): https://www.cmegroup.com/content/dam/cmegroup/education/files/demystifiing-time-series-momentum-strategies.pdf
**Evidence:** 56 futures across commodities, equity indices, currencies, bonds; 1983-01 to 2013-02, monthly. TSMOM Sharpe 1.15 (SIGN rule) vs 1.11 (TREND rule); Ledoit-Wolf p-value shows the two are statistically indistinguishable. Strong-TREND and weak-TREND assets realise time-series momentum of equal size in the first 12 months after formation.
**Critique:** Gross Sharpe, monthly rebalancing, futures universe only (no crypto, no single-stock/CFD costs); the gate is a continuous sigmoid in the paper, not a hard on/off filter.
**Survives costs?** No as an alpha gate: Sharpe is unchanged. It does cut turnover ~24% (costs 163 bp -> ~122 bp), so it helps capacity, not returns.
**Next step:** Use the gate for turnover/cost control, not as a performance filter; test the hard on/off variant separately.
**File:** none (monthly 12-month horizon and continuous sizing are outside the engine's M1-H4 vocabulary)

## 2 · RULE · TREND rule (sigmoid t-stat) cuts turnover ~24% with no Sharpe penalty
**Rules:** Position size = clamp(t-stat of past 12-month daily log returns, -1, +1) instead of sign(+1/-1); combine with an efficient volatility estimator (Yang-Zhang) for a further ~13% turnover cut.
**Source:** same CME PDF above (opened).
**Evidence:** Turnover reduction 24% (t 8.49) from the rule alone; 36% combined with the YZ estimator; trading costs 163 bp/yr -> 105 bp/yr; Sharpe stays ~1.1.
**Critique:** The benefit is capacity/turnover, not alpha; post-GFC Sharpe still collapses without the pairwise-correlation adjustment.
**Survives costs?** Yes: lower rebalancing costs, same Sharpe, higher scalable capital.
**Next step:** Adopt as a turnover control layer in any trend strategy we keep.
**File:** none (needs 12-month horizon + continuous sizing not in engine)

## 3 · NOT-TO-TRADE · Strong past trends reverse harder 6-12 months out
**Rules:** After a strong TREND (|t-stat|>1), expect stronger reversals than after weak trends starting ~6 months out; do not hold through 6-12 months on trend strength alone.
**Source:** same CME PDF, Figure 6 event study (opened).
**Evidence:** 56 futures; strong-TREND assets show much stronger reversals for both long and short positions after the first year; short-side reversals start ~6 months out.
**Critique:** Monthly futures, 1983-2013; reversals are aggregate, not per-trade timing.
**Survives costs?** No edge to harvest; this is a warning against chasing strong trends.
**Next step:** Add a time-exit or reversal filter to any trend rule; test shorter holds.
**File:** none

## 4 · RULE · Trend predictability saturates for large signals; cap the signal
**Rules:** Trend signal saturates for large values: position size should plateau (e.g., at +/-1 or +/-2 vol units) rather than grow linearly with the past return.
**Source:** Lempérière, Deremble, Seager, Potters & Bouchaud, "Two centuries of trend following", arXiv 1404.3274 (PDF opened): https://arxiv.org/pdf/1404.3274
**Evidence:** Commodities, currencies, stock indices, bonds; 1800-2013; t-stat ~5 since 1960 and ~10 since 1800; no degradation of long trends; saturation of the signal for large values.
**Critique:** Monthly/long-horizon futures; saturation point is not given as a number.
**Survives costs?** Improves stability and capacity; not an alpha boost.
**Next step:** Cap trend signals in our H4 trend strategies and test plateau levels as params.
**File:** none

## 5 · NOT-TO-TRADE · Bare 12-month TSMOM alpha comes from volatility scaling, not the trend signal
**Rules:** Unscaled 12-month time-series momentum is statistically indistinguishable from buy-and-hold; only the volatility-scaled version shows alpha.
**Source:** Tse (2016) seminar (search snippet); "Time series momentum and volatility scaling", ScienceDirect (2016) (not opened).
**Evidence:** 55 futures, 1985-2009; volatility-scaled TSMOM alpha 1.08%/month, but volatility-scaled buy-and-hold is similar; significant difference only in the currency sector. Crypto SSRN (2026, snippet) reports a volatility-scaled TSMOM overlay improves full-sample returns (1.86%/week) but does not establish a base effect in the current regime.
**Critique:** Gross, futures, no crypto in the main study; snippet-level evidence for crypto.
**Survives costs?** No: matches TradeLab's failed tsmom_12m; bare 12-month sign earns nothing after costs.
**Next step:** Do not deploy bare 12-month TSMOM; keep volatility scaling and cost accounting; revisit only as a gate on an existing trigger.
**File:** none (already failed in TradeLab)

## Good places for future searches
- https://www.cmegroup.com/content/dam/cmegroup/education/files/demystifiing-time-series-momentum-strategies.pdf: opened; exact TREND rule, turnover, costs, and strong/weak event study.
- https://arxiv.org/pdf/1404.3274: opened; two centuries of trend evidence and signal saturation.
- https://www.sciencedirect.com/science/article/pii/S1386418116301379: volatility-scaling vs TSMOM (not opened; snippet only).
- https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7405060: crypto TSMOM regime/aging (PDF blocked; snippet only).
- https://github.com/coello380/time-series-momentum: open implementation of Hamill/Rattray/van Hemert vol-scaled TSMOM with costs.
- https://github.com/mehul532/time-series-momentum-backtester: ETF backtester with costs and walk-forward evaluation.
