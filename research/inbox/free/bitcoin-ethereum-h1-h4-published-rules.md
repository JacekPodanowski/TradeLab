# bitcoin-ethereum-h1-h4-published-rules
Searched: SSRN/Concretum paper PDFs, GitHub backtest repos (btc-strategy-lab, retail-crypto-alpha, quantsarahz regime), vendor/practitioner pages. Result: 5 items (2 with draft files). Blocked or empty sites: papers.ssrn.com (Cloudflare, abstract via search only); quantifiedstrategies.com (bot wall); several vendor pages gave only headline numbers (no rules).

## 1 · STRATEGY · Bitcoin long-only very-long-EMA regime reclaim
**Rules:** BTC/USDT spot, 1h, long-only, one position. EMA of 600 hours (~25 days). **Buy** when the close crosses above the EMA. **Sell** when the close falls 2% below the EMA. Source's 4th rule (skip entries when perp funding 3-day mean is in the top 45% of its trailing 180-day range) needs a funding feed TradeLab lacks, so it is left out. Source stop is a hard −15% (Freqtrade); our file uses an ATR catastrophe stop as a param.
**Source:** wiktorj137, "btc-strategy-lab" — https://github.com/wiktorj137/btc-strategy-lab ; strategy is a parameterised `EMAPriceCrossoverWithThreshold` by Paul Csapak (MIT).
**Evidence:** 2019-10→2026 (~6.5y), 96 trades, 0.1%/side. Rules 1–3: +1,353% at −49.4% max DD. All 4: +1,604% / −33.8% DD / CAGR 50.9% / Sharpe 1.31 / Sortino 1.42 / Calmar 1.51 (B&H +781% / −76.6%). Walk-forward (24-month fit, 6-month test): 8/13 windows, +1,125% OOS vs BTC +734%. PBO 0.21. Fails generalization: ETH +84% vs +53%, but DOGE/AVAX/LINK/XRP/BNB/SOL all lag or lose.
**Critique:** picked as winner of a 42-strategy benchmark then a 4th rule added, neither counted in the deflated-Sharpe trial count; the author states the shipped strategy does **not** clear that gate. One walk-forward window (H2 2020, +182%) carries the OOS result; the optimal EMA drifts 500–1200 across windows, so some of the sweep is noise. Cannot separate "BTC trends differently" from "fitted to one series".
**Survives costs?** Source pays 0.1%/side and still clears; turnover ~14 trades/yr keeps BTCUSD spread(20)+slip(10) small per trade. Main risk is a small sample (96 trades), not fees.
**Next step:** test BTCUSD 10y; drop rule 4; sweep EMA ∈ [300,400,600,800,1000] and exit ∈ [0.5,3.0]%.
**File:** strategies/btc_ema_regime_long/v1.tsf.yaml

## 2 · STRATEGY · Crypto long-only Donchian trend with Donchian-mid trailing exit (ensemble + vol target)
**Rules:** Daily, long-only. Donchian channel computed on **closes**. **Enter** when close reaches the n-day upper band. **Exit** when close falls to the ratcheting trailing stop = max(previous stop, n-day Donchian mid); initial stop = mid at entry. Master model = equal-weight ensemble of n ∈ {5,10,20,30,60,90,150,250,360}. Sizing = 25% target ÷ 3-month annualized vol, capped 200%. Costs 10 bps; volatility-driven rebalances only if drift >20%. Our file is a single-horizon, fixed-size H4-executed version (daily signal read as D1 context).
**Source:** Zarattini, Pagani & Barbon, "Catching Crypto Trends", SSRN 5209907 — https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf (SSRN page itself is blocked).
**Evidence:** BTC Jan 2015–Mar 2025: Combo CAGR 30%, vol 17%, Sharpe 1.58, Sortino 2.03, MDD 19% (vs >80% B&H), alpha 14%; short horizons 5–30d Sharpe 1.55–1.66; 20d model = 78 trades. Table 1 is gross of costs; the paper's net-of-10bp + 20%-threshold figures keep "Sharpe above 1.5" (top-10 diversified net Sharpe 1.57). ETH (Aug 2015–Mar 2025), net: CAGR 27%, Sharpe 1.51, MDD 15%, Sortino 1.22. Survivorship-free 21,616-coin panel; top-40 liquidity selection bias admitted.
**Critique:** edge sits in the exit/sizing, not the entry (the paper says the indicator choice is secondary); the short-horizon models that look best are the most cost-sensitive; 10 bps may understate taker fees. Marked as law/revisited because known.md's failed `donchian_trend` used an ATR trail — this uses a Donchian-mid trailing stop plus vol targeting, which is the paper's actual claim.
**Survives costs?** Yes in the paper's terms (Sharpe ~1.6 gross leaves headroom); the 5–20d horizons are where cost bites, so prefer 20–60d.
**Next step:** test single 20d and the ensemble; vary the exit (Donchian mid vs ATR trail) to isolate what the paper credits.
**File:** strategies/crypto_donchian_trend/v1.tsf.yaml

## 3 · NOT-TO-TRADE · BTC funding-rate, order-flow and crowd-positioning signals intraday
**Rules:** (as claimed) Fade crowded funding (funding-rate z-score mean reversion at 1.7σ/2.3σ); trade order-flow / open-interest / long-short-account-ratio features at 15m–24h.
**Sources:** wiktorj137/btc-strategy-lab — https://github.com/wiktorj137/btc-strategy-lab ; Mykola-Quant/retail-crypto-alpha — https://github.com/Mykola-Quant/retail-crypto-alpha
**Evidence:** Funding predicts returns but needs days: +7.6 bps at 4h, +27 bps at 24h, +69 bps at 72h, and the **sign flipped in 2023**. Order flow (592k rows, 7 features, split-half): best edges 0.7 bps (15m), 2.6 bps (1h), 9.4 bps (4h, sign-flips between halves), 42.7 bps (24h, stable but decays −76→−14 bps). Long-short account ratio entry filter: best full-sample setting worse than none over the last 2 years. Retail-crypto-alpha: funding z-score MR null over 3.5y (~3,800 intervals) at ~0.13% round-trip; every signal family noise or negative OOS.
**Critique:** multiple-testing risk high across many features; "stable" 24h effects decay over time — a moving target.
**Survives costs?** No — intraday edges are an order of magnitude below the fee floor.
**Next step:** do not trade; use funding only as a one-sided "don't chase froth" filter, if at all.

## 4 · NOT-TO-TRADE · The public-strategy benchmark: most published BTC/ETH systems lose after costs
**Rules:** n/a (benchmark of published Freqtrade strategies on identical data and fees, plus a day-trading fee study).
**Source:** wiktorj137/btc-strategy-lab — https://github.com/wiktorj137/btc-strategy-lab
**Evidence:** 42 public strategies with >20 trades: only 3 beat BTC B&H, 33 lost money, median return −81%. Of 22 5-minute strategies: 1 profitable, median −95.6%; `EMASkipPump` made 5,953 trades and paid 1,191% of capital in fees. Win-rate trap: `Strategy001` won 88.6% of trades and finished −98.6%.
**Critique:** the author flags the benchmark as unfair to multi-pair strategies (run on one pair, max_open_trades=1), so some "losers" were run wrong — the true loss rate is somewhat lower.
**Survives costs?** No — high-turnover public strategies are structurally fee-negative at retail fees.
**Next step:** use as the prior that any new BTC/ETH day-trading draft must beat a high bar, not as an edge.

## 5 · RULE · Volatility targeting + 200-day trend filter cut crypto drawdowns (no alpha)
**Rules:** Scale exposure to min(1, ~20% target ÷ realized volatility); hold the asset only while price is above its 200-day moving average, else cash.
**Source:** Mykola-Quant/retail-crypto-alpha — https://github.com/Mykola-Quant/retail-crypto-alpha
**Evidence:** 8 years of daily data, 6 assets, parameter-plateau checked, fixed round values. BTC max DD ≈ −83% → −29% with Sharpe ≈0.66 → ≈0.69; ETH Sharpe ≈0.55 → ≈0.77 (trend filter avoided deep declines). Trend filter helped trending assets (ETH, SOL) and hurt choppy ones (XRP, TRX); vol targeting helped more uniformly.
**Critique:** picks no direction and creates no alpha; the best overlay differs per asset, so choosing it after the fact is overfitting.
**Survives costs?** Daily rebalancing is cheap; it only changes exposure geometry, not turnover of a signal.
**Next step:** apply as a position-sizing/overlay on items 1–2 rather than as a standalone entry.

## Good places for future searches
- https://github.com/wiktorj137/btc-strategy-lab — the validation harness (PBO, walk-forward) and the 42-strategy benchmark; best single source here.
- https://github.com/Mykola-Quant/retail-crypto-alpha — honest negative-results study; strong on what *fails*.
- https://github.com/quantsarahz/btcusdt-regime-multistrategy-trading — BTCUSDT regime classification (trend/range × vol), walk-forward OOS Sharpe 0.642 vs B&H 0.566; too many moving parts for one draft, worth a LEAD.
- https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf — full trend paper with tables; SSRN landing page is blocked.
- BTC–ETH pairs/stat-arb (lead only, not coded): pterletskiy/jubina/Jimit-Nahar repos — our single-symbol engine cannot express the spread.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `btc_ema_regime_long` (strategy): Imported: `strategies/btc_ema_regime_long/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `crypto_donchian_trend` (strategy): Imported: `strategies/crypto_donchian_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
