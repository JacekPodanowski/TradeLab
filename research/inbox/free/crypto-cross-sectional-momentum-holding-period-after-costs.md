# crypto-cross-sectional-momentum-holding-period-after-costs
Searched: web search, GitHub API, Starkiller Capital, JAI PDF (Dobrynskaya), three GitHub repos, Quant Buffet. Result: 4 items. Blocked or empty sites: SSRN (abstracts 4322637 and 3985631 return the Cloudflare/origin block), so numbers came from the Starkiller mirror and the JAI PDF; Quant Buffet's own "live backtest" is an unrelated BTC/ETH 252-day absolute-momentum snippet, so only its paper summary was used.

## 1 · STRATEGY · Long-only top-quintile crypto momentum, 30-day lookback, 7-day hold, BTC 5/50 EMA overlay
**Rules:** Universe: coins on ≥3 exchanges (≥1 CeFi) with ≥$5M average daily dollar volume on half of the prior 30 days; 57-venue aggregated daily OHLC. Every Thursday 00:00 UTC rank by trailing 30-calendar-day return; hold the top quintile equal-weight for 7 days, then re-rank. Long only. Overlay: hold only while BTC's 5-day EMA > 50-day EMA; exit to cash on the bearish cross. No stop in the source. On our five coins "top quintile" is the single best coin (draft).
**Source:** Starkiller Capital (L. Drogen, C. Hoffstein, K. Otte), "Cross-sectional Momentum in Cryptocurrency Markets", 11 Jan 2023: https://www.starkiller.capital/post/cross-sectional-momentum-in-cryptocurrency-markets
**Evidence:** 2018-04 to 2022-11; in-sample to 2021-03-01, rest out-of-sample. IS: top quintile +69.17%/yr, equal-weight universe +36.32%, BTC +96.99%. OOS: top -2.35%, EW -29.93%, BTC -37.82%. Full sample: top 37.8%, bottom -33.8%, EW 11.7%, BTC 28.7%. Lookbacks 10-35d with 7d rebalance were best; the exact choice inside that range did not flip the OOS result. Zero-cost base; 50bp cuts IS by 30pp and OOS by 12pp; 125bp makes the top quintile underperform BTC. 5/50 overlay: 93.3%/yr full sample, max DD 45% vs 75%. No Sharpe, worst year or code published.
**Critique:** The full-sample return is mostly 2020-21 beta; the OOS top quintile is negative before costs. Long-only only (they say shorting the tail is impractical), fixed ex-post exchange/universe filters, and the BTC 5/50 overlay carries much of the result. 30d chosen from a grid; no multiple-testing correction; no year-by-year table.
**Survives costs?** Doubtful. Their own 50bp assumption already takes OOS to about -14pp/yr. Our weekly all-in turn is roughly 25-40bp on BTC/ETH (30 price units spread+slip plus 7 nights of 30 swap, on a $60k-100k BTC position) but about 70-190bp on XRP/SOL/XMR (spread alone 0.8-4.0 price units). That is at or beyond their 125bp break-even, and the long-only top coin still carries full coin beta.
**Next step:** Test the top-of-five long-only rotation on H4, Thursday rebalance, with and without the BTC 5/50 overlay, against equal-weight all-five; report yearly.
**File:** strategies/crypto_xsec_momentum_top_30d_7d/v1.tsf.yaml

## 2 · STRATEGY · 2-week formation / 2-week holding cross-sectional momentum (long top / short bottom)
**Rules:** Rank all eligible coins by trailing 2-week (14-day) return; long the top 30%, short the bottom 30%, cap-weighted, hold 2 weeks, weekly rebalance with 1/K overlap. Non-overlapping version: rebalance every 2 weeks. Draft: every Thursday 00:00 UTC rank our five coins, long the single top coin and short the single bottom coin for 14 days, with weekly re-entry.
**Source:** V. Dobrynskaya, "Cryptocurrency Momentum and Reversal", Journal of Alternative Investments, Summer 2023: https://www.pm-research.com/content/iijaltinv/early/2023/03/25/jai.2023.1.189.full.pdf
**Evidence:** About 2,000 coins (mcap > $1M), 2014-2020, weekly CMC data. Best cell 2/2: +70%/yr, t=2.26. 1/2 +57% (1.66), 2/1 +30% (0.70), 1/1 +40% (0.75), 4/1 +17% (0.29), 4/2 -3%. Non-overlapping rebalance every 2 weeks: 2/2 +75%/yr, t=1.48. Authors say momentum is less significant in recent years; no OOS split. Their own bid-ask estimates: mean 5.4% / median 4.3% (> $1M mcap), mean 4.0% / median 3.28% (> $100M).
**Critique:** Heavy 2014-20/2017-bubble sample; only 2/2 is significant, and even that is weak at t=2.26 with no out-of-sample. Value-weighted top 30% lets one large winner carry the result. The paper's dismissal of 3-4% spreads against 70%/yr is wrong for the WML: 70%/yr is 2.7% per 2-week hold, the same order as one leg's spread, and a long-short round trip pays both legs. Shorting the tail was not implementable in their data.
**Survives costs?** No on most of our book. A 2-week hold pays 14 swap nights: roughly 45-80bp round trip on BTC/ETH, but about 120-350bp on XRP/SOL/XMR (spread plus swap). The gross 2.7% per 2-week spread can cover BTC/ETH in the best years only; XRP/SOL/XMR cannot. With the edge insignificant and decaying, the honest read is negative to marginal.
**Next step:** Test the five-coin top/bottom rotation at 2-week lookback and 2-week hold, weekly overlap, 3Y/5Y/10Y plus yearly; include a random top/bottom control.
**File:** strategies/crypto_xsec_momentum_2w2w/v1.tsf.yaml

## 3 · NOT-TO-TRADE · Market-neutral 30-day/7-day cross-sectional momentum (top/bottom third)
**Rules:** 18-20 liquid coins; 30-day lookback (one version skips the last 2 days); weekly rebalance; long top third/quintile, short bottom third/quintile; dollar-neutral, gross 1; 10-20bp cost per unit turnover.
**Source:** https://github.com/christianmacion/cross-sectional-momentum (exact `run.py`); https://github.com/afries24/crypto-cross-sectional-momentum (holdout); https://github.com/arrnavlekhi-gif/crypto-cross-sectional-momentum (validation).
**Evidence:** Christian Macion, 18 coins, Binance daily 2018-2026, 10bp: full Sharpe 0.59 (t 1.71), in-sample 0.91, locked OOS -0.03, block-bootstrap 95% CI [-0.02, +1.20], deflated Sharpe 0.60 (m=8), max DD -49%. afries24, 12 coins, 2020-2024.06, 20bp: dollar-neutral holdout 2023-01 to 2024-06 Sharpe 0.06, +0.18%/yr, vs a long-biased primary Sharpe 1.33 with gross exposure 0.15, BTC beta 0.10 and alpha t 0.91. arrnavlekhi, 20 coins, 2021-2024 development, 20bp: best frozen 90-day/7-day Sharpe 0.91 (p 0.038), time OOS 2025-26 Sharpe -0.35 (p 0.61), cross-asset OOS 0.15 (p 0.65).
**Critique:** Different universes/lookbacks, but all three lock fixed survivor universes (an upward bias) and still find zero out of sample. 10-20bp is optimistic versus our swap-inclusive costs. The afries24 "primary" positive result is long-biased beta, not the market-neutral factor, and its alpha is not significant.
**Survives costs?** No. The factor is already zero out of sample at 10-20bp; our all-in round trip is 2-10x that. Do not allocate to the dollar-neutral version.
**Next step:** Use this as the null: the item-2 draft must beat a random top/bottom selection on the same universe and dates.

## 4 · RULE · Momentum lives below about 2 weeks; a 4-week lookback does not pay and 4-6 weeks reverses
**Rules:** Use a 1-2 week formation and hold at most 2 weeks. Do not extend a 4-week momentum lookback into a multi-week hold: the winner-minus-loser sign flips. If trading the flip side, it is a reversal strategy (long past losers), not momentum.
**Source:** Dobrynskaya (2023) J/K tables, same PDF as item 2; Cong, Karolyi, Tang & Zhao rules summarised at https://www.quantbuffet.com/en/strategies/cross-sectional-momentum-in-large-cryptos (SSRN 3985631 blocked).
**Evidence:** J=4/K=1 +17%/yr (t 0.29), 4/2 -3%. Rebalanced every 4 weeks, a 4-week sort held 12 weeks earns -195%/yr (t -3.13); the paper calls the 4-6 week sort with 6-8 week rebalancing the greatest reversal, above 100%/yr. Exhibit 5 shows why the sign flips: a 1-week sort held 12 weeks has winners +337%/yr and losers +1,375%/yr, so the winner-minus-loser is strongly negative. The Cong et al. summary also sorts on a 2-week lookback into deciles, weekly rebalance, value-weighted. Costs not modelled in either.
**Critique:** One 2014-2020 sample; weekly CMC data; the reversal leg is partly the market's rising tide and is a different strategy with its own cost problem. No year-by-year and no OOS.
**Survives costs?** As a filter, yes: it removes the 4-week/high-turnover combinations that are worst after spreads and swaps. The tradable conclusion is that only the 2-week cell deserves a test, and even that is marginal on our costs.
**Next step:** Do not spend a 4-week momentum test; if the reversal is tested, do it separately as long past 4-6 week losers over a 6-8 week hold.

## Good places for future searches
- https://www.starkiller.capital/blog: practitioner crypto research with full rules, IS/OOS split and a cost-sensitivity table (fetched clean).
- https://www.pm-research.com/content/iijaltinv/early/2023/03/25/jai.2023.1.189.full.pdf: full J/K horizon grid and spread estimates; the best single table for sorting/holding periods.
- https://github.com/christianmacion/cross-sectional-momentum: exact `run.py`, locked OOS and deflated Sharpe; honest negative.
- https://github.com/afries24/crypto-cross-sectional-momentum: exact code, 2023-24 holdout, but README claims need checking against the code.
- https://github.com/arrnavlekhi-gif/crypto-cross-sectional-momentum: cost/regime/robustness diagnostics and two out-of-sample tests.
- https://www.quantbuffet.com/en/strategies/cross-sectional-momentum-in-large-cryptos: paper summaries; its onsite backtest code is mismatched, use the rules only.
- SSRN (4322637, 3985631) is blocked; use the author/vendor mirrors above.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `crypto_xsec_momentum_top_30d_7d` (strategy): Imported: `strategies/crypto_xsec_momentum_top_30d_7d/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `crypto_xsec_momentum_2w2w` (strategy): Imported: `strategies/crypto_xsec_momentum_2w2w/v1.tsf.yaml`, untested; the Lab tests it by itself
