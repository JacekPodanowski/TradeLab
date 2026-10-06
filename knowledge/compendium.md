# The compendium: what we know works

**Read this first whenever you work on strategies** (CLAUDE.md). It holds **only what our own tests proved after
costs** (the rule: knowledge/README.md), so everything here can be built on. Nothing else belongs here: the rules
still under test wait in [under_test.md](under_test.md) (`tradelab knowledge check` lists their tests' state), and what
failed is one line each in [failed.md](failed.md): read it before you try an idea, so nothing is tried twice
without a new reason.

## Proven

### K-trends-003 · The 5-minute opening-range breakout is real on US index ETFs, but thin after costs
**Rule:** Trading in the direction of the first 5-minute bar at the New York open, stop at its other end, target 10R, earned large returns on QQQ; an independent replication found it falls to about break-even at 2 cents per share of slippage, and one filter's gain came mostly from a single year (2022).
**Applies to:** NAS100 at the New York open, M5.
**Source:** Zarattini, C. & Aziz, A. (2023), Can Day Trading Really Be Profitable?, SSRN 4416622; replication with a cost test: github.com/giovannibrusco/zarattini-2023-orb-qqq (practitioner, not reviewed by us).
**Evidence:** paper plus practitioner replication; proven by us (below)
**Use:** index_orb trades it. Distrust any filter whose gain sits in one year.
**Tested by:** strategy index_orb (NAS100 M15 opening-range breakout): 5Y +0.14R a trade ±0.12 on 868 trades, 10Y +0.15R ±0.09 on 1,687, after costs v2 (results/BACKFILL.md, 2026-10-02). The event study of nas100_orb_breakout (1-ATR stop, M5) was rejected: the edge needs index_orb's exits. Holdout exam not run yet. **Cost risk (audit A-25, 2026-10-06):** at 7 points of NAS100 slippage a fill (the model's 0.5) it loses: 5Y −0.13R ±0.105 on 868, 10Y −0.29R ±0.07 on 1,687 (results/jobs/index-orb-slippage-7.md); jobs at 2, 3 and 5 points find its break-even. **Placebo (audit A-26, 2026-10-06):** does its direction beat a random direction at the same moments? control/jobs/placebo-orb.yaml (5Y, 10Y); a gold NY ORB failed exactly this test (K-gold-003). **Passed 2026-10-06:** p 0.018 on 5Y, p 0.001 on 10Y (results/jobs/placebo-orb.md): its direction beats a coin, so the edge is the first bar's direction, not only the open's timing. **Break-even (2026-10-06 06:07):** 10Y +0.02R ±0.085 at 2 points, −0.06R at 3, −0.18R at 5: proven only below ~1-2 points a fill; the Trader's real fills decide (T-53).
**Result (strategy index_orb, 2026-10-01):** v1 1Y +0.104 ±0.245R/tr, 172 trades; 3Y +0.118 ±0.156R/tr, 514 trades; 5Y +0.144 ±0.122R/tr, 868 trades; 10Y +0.150 ±0.090R/tr, 1687 trades → results/BACKFILL.md
**Result (job placebo-orb, 2026-10-06):** index_orb@v1 5Y: beats the placebo (p 0.018, 866 signals); index_orb@v1 10Y: beats the placebo (p 0.001, 1683 signals); nas100_orb_retrace@v1 5Y: no better than a random direction (p 0.203, 308 signals); nas100_orb_retrace@v1 10Y: no better than a random direction (p 0.722, 518 signals) → results/jobs/placebo-orb.md

### K-gold-003 · Gold's New York opening-range breakout has no direction edge
**Kind:** negative (what not to trade: the test failing proves it)
**Rule:** Trading XAUUSD in the direction of a break of its first New York half hour (13:30-14:00 UTC, stop at the range's other side, 2R) does no better than the same trades in a random direction: the breakout's timing catches volatility, its direction carries nothing.
**Applies to:** XAUUSD, M5, the New York cash open.
**Source:** Validated Research Team (2026-06-19), Opening Range Breakout (XAUUSD) Backtest: 2/11 Gates, validatedstrategies.com/strategy/ORB (Dukascopy M5 2017-2026, 2,390 trades, PF 0.934 at $0.40 round trip; real PF below the 95th percentile of 200 random-direction runs: 11.5% of them beat it; retired); walkforwardhq.com/orb (47.5M ORB variants, 7 markets incl. gold: none beats a coin-flip placebo after multiple-testing correction; not read by us). Free inbox 2026-10-06, the first source checked.
**Evidence:** practitioner
**Tested by:** strategy us_open_orb (its XAUUSD track, backfill) and its random-direction placebo, control/jobs/placebo-others.yaml
**Result (strategy us_open_orb, 2026-10-06):** v1 1Y -0.109 ±0.201R/tr, 365 trades; 3Y -0.134 ±0.111R/tr, 1103 trades; 5Y -0.141 ±0.084R/tr, 1773 trades; 10Y -0.196 ±0.064R/tr, 2883 trades → results/BACKFILL.md
**Result (job placebo-others, 2026-10-06):** us_open_orb@v1 5Y: no better than a random direction (p 0.734, 1773 signals); xtiusd_pit_orb@v1 5Y: no better than a random direction (p 0.255, 721 signals); london_breakout_au@v1 5Y: no better than a random direction (p 0.841, 1057 signals); xauusd_asia_drift@v1 5Y: beats the placebo (p 0.006, 1286 signals) → results/jobs/placebo-others.md
**Use:** what not to trade: no filter or sweep rescues an archetype that fails its placebo (the source's pre-registered rule); index_orb on NAS100 faces the same test (control/jobs/placebo-orb.yaml).
**Confirmed (2026-10-06):** our us_open_orb (index_orb's rules on XAUUSD, XTIUSD, BTCUSD) lost (5Y -0.14R/tr ±0.08 on 1,773) and was no better than a random direction (placebo p 0.73); archived. Only NAS100's open carries a direction (K-trends-003).

## Failed

40 entries in [failed.md](failed.md): one short line each.
