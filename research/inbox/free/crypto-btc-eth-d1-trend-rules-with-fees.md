# crypto-btc-eth-d1-trend-rules-with-fees
Searched: Concretum and Monash PDFs, web search, GitHub (OctopusTakopi, cagriKarakulak, PeterLP123, buffettlaw, Globe-Research, johnmives). Result: 5 items. Blocked or empty sites: quantifiedstrategies.com (reCAPTCHA), mql5.com forum, SSRN full text (Cloudflare).

## 1 · STRATEGY · Donchian channel trend with midline trail (Concretum crypto Combo) · BTCUSD, ETHUSD
**Rules:** Long-only. Timeframe daily; symbol BTCUSD, ETHUSD. Entry: the close prints a new n-day high (source averages n = 5,10,20,30,60,90,150,250,360 d; file default 60). Exit: first close below the Donchian midline; the stop is the running maximum of the midline, which never moves down. Size to ~25% annualized vol (source); the file uses the default sizer. No shorts.
**Source:** Zarattini, Pagani & Barbon (2025), "Catching Crypto Trends", Concretum Research, https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf
**Evidence:** CoinMarketCap daily closes 2010–Mar 2025, survivorship-free. BTC 2015–2025 Combo Sharpe 1.58, MDD 19%, alpha ~14%; with 10 bps costs and a 20% rebalance band, BTC CAGR 30% Sharpe 1.56, ETH CAGR 27% Sharpe 1.51. Costs modeled at 10/25/50 bps. Not live, not independently replicated.
**Critique:** Daily CoinMarketCap closes, not our CFDs; long-only, so it rides 2015-2021; the 20% no-trade band carries much of the cost result; no OOS split stated.
**Survives costs?** Transaction costs are small (BTC RT ≈ 40 units ≈ 6.7 bps; ETH ≈ 3.5 units). The risk is our swap: a long pays -30/night BTC and -1.5/night ETH ≈ 5 bps/night ≈ 18%/yr; a trend hold of weeks-to-months pays many nights. The source uses perp funding (near zero, sometimes positive for longs), not a fixed charge. Carry could eat the ~14% alpha — this is the decisive test.
**Next step:** run the Combo on our BTCUSD/ETHUSD with the 9 lookbacks and the swap, and compare net to HODL and to the failed crypto Donchian lines.
**File:** strategies/concretum_donchian_trend/v1.tsf.yaml

## 2 · STRATEGY · Crypto moving-average trend (Monash) · BTCUSD, ETHUSD
**Rules:** Long-only. Daily. Entry: close above its n-day simple moving average; exit: first close below it; n = 20, 65, 150, 200 d (BTC prefers 65, ETH 20). No stop in the source. No shorts.
**Source:** Trinh Le & Ummul Ruthbah (2023), "Trend-following Strategies for Crypto Investors", Monash Business School, https://www.monash.edu/__data/assets/pdf_file/0011/3744821/Trend-following-Strategies-for-Crypto-Investors.pdf
**Evidence:** BTC/ETH over a long sample; Mom20 BTC gross Sharpe 1.68 → 1.25 at 0.5% cost; costs tested 0.1/0.25/0.5%; no NAS100 correlation. Not live.
**Critique:** Very close to the failed `btc_20d_momentum` / Liu-Tsyvinski line (excess +0.08R, -0.08R as a trade, BTC only). New evidence = ETH, several lookbacks, net-of-cost numbers. The failed test used a fixed 2-ATR target, which caps trend payoff; a price-vs-MA exit keeps the big moves, so they are not the same trade.
**Survives costs?** Turnover is low, so spread is not the issue; same swap problem as item 1 for weeks-long holds. The paper's 0.5% cost ≈ 50 bps ≈ 10× our BTC round trip and it still shows a positive edge — promising only if the swap does not dominate.
**Next step:** test n=20/65 on BTCUSD/ETHUSD with the price<MA exit and the swap; compare directly to the failed 20d-momentum formation.
**File:** strategies/crypto_ma_momentum_d1/v1.tsf.yaml

## 3 · RULE · The crypto trend edge is breadth and funding, not single-market skill
**Rules (fact):** on 788 Binance USDT perps a 7-component daily CTA has net Sharpe 1.04 (0.68 design / 1.54 holdout), but the median per-symbol net Sharpe is only ~0.096 and just 60% of symbols are positive; funding drag ≈ 0.
**Source:** OctopusTakopi, crypto-trend-following, https://github.com/OctopusTakopi/crypto-trend-following (README, report.md, SOURCE.md; reproduces a Nov 2022 thread)
**Evidence:** 788 symbols, hourly→daily; EWMA fast/slow log-price cross with tanh response, inverse-vol, 20% vol target, buffering.
**Critique:** computed on perps where funding is the cost and breadth is free; we trade two CFDs and pay a fixed swap.
**Survives costs?** Cost-free evidence: expect a single BTC/ETH trend system to be weak (median ~0.1 Sharpe), so items 1-2 must clear a high bar.
**Next step:** use as the prior when reading items 1-2; do not expect a single-market Sharpe much above ~0.5.

## 4 · LEAD · AQR-style crypto TSMOM (portfolio) — adapt to BTC/ETH with care
**Rules:** Sign of 1M/3M/12M returns, equal-weight, inverse-vol, 20% vol target, daily rebalance, top-100 liquidity.
**Source:** cagriKarakulak, aqr-tsmom-crypto, https://github.com/cagriKarakulak/aqr-tsmom-crypto
**Evidence:** 532 pairs, ~2020-2026; net Sharpe 1.08, gross 1.47; 0.05%+0.05% = 10 bps RT, funding settled.
**Critique:** nearly all edge is cross-sectional breadth; on BTC/ETH alone the signal is one slow momentum bet, close to the failed FX/tsmom lines.
**Survives costs?** Not testable on two symbols; would need a broad crypto universe.
**Next step:** revisit only if more crypto CFDs are added.

## 5 · NOT-TO-TRADE · BTC/ETH H1 trend + lead-lag (COMP0051)
**Rules:** BTC/ETH H1, MA trend (n=12/24/36 h) plus a BTC↔ETH lead-lag (m=2/4/6 h), 10× leverage.
**Source:** buffettlaw, BTC-ETH-Trend-following-and-Lead-lag-Trading-Strategies, https://github.com/buffettlaw
**Evidence:** Binance H1, 2025-03-25→2025-12-25 (9 months); reports very large OOS returns and Sharpe ~26.
**Critique:** 9-month window, leverage, and short MA windows; the Sharpe is a leverage/window artefact, not evidence.
**Survives costs?** No — 12-36h MAs on H1 churn and pay 6.7 bps per BTC round trip plus swap.
**Next step:** none.

## Good places for future searches
- https://github.com/Globe-Research/bittrends: "A decade of trend following returns in crypto-asset markets"; notebooks + MovingAverage.py, likely daily BTC/ETH trend P&L with cost assumptions (not read yet).
- https://concretumgroup.com/wp-content/uploads/2026/02/Catching-Crypto-Trends.pdf: full paper — the 9-lookback Combo, the 20% rebalance band, and a long-short variant.
- https://www.monash.edu/__data/assets/pdf_file/0011/3744821/Trend-following-Strategies-for-Crypto-Investors.pdf: per-lookback tables; trade counts and ETH 20d numbers.
- https://github.com/PeterLP123/systematic-crypto-research: cost-aware walk-forward, OOS Sharpe 1.30, 263-day post-selection 1.251; Abdi-Ranaldo spreads; a useful cost model (not BTC/ETH-only).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `concretum_donchian_trend` (strategy): Imported: `strategies/concretum_donchian_trend/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `crypto_ma_momentum_d1` (strategy): Imported: `strategies/crypto_ma_momentum_d1/v1.tsf.yaml`, untested; the Lab tests it by itself
