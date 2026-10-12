# sol-eth-h4-d1-rules-with-fees
Searched: GitHub REST (repo search, trees, raw backtest code) on 12 Oct 2026. Result: 5 items (1 strategy draft, 1 kill-list, 1 lead, 2 rules). Blocked or empty sites: none.
Also read but not brought: `FarisZnf/...RSI-Momentum...` (ETH/SOL/BNB 4H RSI(14) cross>65 + EMA200 + ADX>20 + volume; ~32-38 trades 2024-26; README +106%/Sharpe 1.53 for ETH vs its own v5 report +41.8%, and its RSI high-band-momentum family was already rejected on gold) and `jaswanthobbu645-hub/tightened-supertrend-alpha` (SuperTrend 15m, 4 months — failed family, too short).

## 1 · STRATEGY · Apex — 180-day (1080-bar) high breakout, 4H, ETH + SOL
**Rules:** long only. At the 4H close, signal when close > highest high of the previous 1080 bars (~180 days) AND close > SMA50 > SMA200 AND volume > 1.5× 20-bar average volume. Enter at the next 4H bar's open. Initial stop = entry − 2×ATR(14); at +2R take 50% off and move the stop to break-even; trail the remaining half with the 20-bar low. 2% risk/trade, max 3 concurrent, 8-symbol universe (BTC, ETH, SOL, LINK, ADA, ARB, SUI, SEI), max 20× leverage. Costs 0.10%/leg, slippage 0, funding not modeled. Symbols here: ETHUSDT/SOLUSDT.
**Source:** EstebanSP23, "Crypto Systematic Trading Research" — https://github.com/EstebanSP23/crypto_systematic_research — `2_strategies/02_apex_no_pyramid/README.md`, `walkforward.py` (apex_signal).
**Evidence:** Binance 4H, 2022-01-01 → 2026-05-31. P1 train (2022-23): 19 trades, 57.9% WR, +1.26R, −6.5% DD, **+24.2% APY**. P2 fresh exam (2024-26): 47 trades, 38.3% WR, **+0.20R**, −14.1% DD, **+6.1% APY**. Sensitivity grid 27/27 cells positive P1 & P2 expectancy, 26/27 positive P2 APY (median +6.0%). Per-asset across both periods: ETH 8 trades, 62.5% WR, +7.8R; SOL 9 trades, 44.4% WR, +7.2R. 2025 P&L −$93 (decay). Not replicated by us.
**Critique:** 8-9 trades per symbol over 4.4 years is far too few to trust per-symbol; the positive result rides on the whole 8-asset basket and top-outliers (top 3 trades = 51% of profit). Stops fill at the exact level (gap-through ignored, optimistic); funding not modeled. The author calls the 50/200 SMA filter "largely redundant". The 180-day breakout is in the skip-listed breakout/Donchian family (the failed `d1_breakout_55_h4` was a 55-day high on H4) — the new evidence is the true P1/P2 walk-forward split and the 27-cell robustness.
**Survives costs?** ETH: our round trip ≈ spread 1.5 + 2×slippage 1 = 3.5 ≈ 0.14% of ~$2,542, comparable to the author's 0.20% round trip, so his ETH numbers roughly carry. SOL: spread 0.5 (0.45% of ~$112 on its own) + 2×slippage 0.3 = ~1.0% round trip — ~5× his charge, so SOL very likely fails. Low trade count means neither is provable on 10y alone.
**Next step:** run the draft on ETHUSD and SOLUSD H4; test with and without the volume filter; count gap-through stop fills vs the level-fill assumption.
**File:** strategies/apex_180d_breakout/v1.tsf.yaml
Note: the source's volume>1.5× filter and its 50%-off-at-2R partial exit are not expressible in the engine vocabulary (no volume input, no partial scale-out), so the draft omits the volume filter and approximates the scale-out with break-even-at-2R + 20-bar-low trail; max_hold is the engine's required non-forever exit, not the source's.

## 2 · NOT-TO-TRADE · Crypto 4H/1H/1D rules that lost after 0.10%/leg fees (the repo's own kill list)
**Rules (as published, 8-coin 4H universe unless noted):**
- *Setup A "Spring"*: long when score ≥8/10 — BBWP<30 (and <15), ATR falling over 5 bars, close>50SMA>200SMA, close>80% of ATH, close>20-bar high, volume>1.5×20-avg, close in upper 70% of range; stop 2×ATR; 50% at 2R then trail 20-bar low. 4H: 250 trades, **+6.0% APY, −38.5% DD**; the "curated" refinement was worse (+0.4% APY).
- *Setup A on 1H*: same signal, 1H: 904 trades, **−34.2% APY, −87.2% DD** vs 1D +4.3% APY (fee drag).
- *Counterpunch*: 1H BTC mean reversion — a 2-3 ATR drop then a reversal candle; stop 1R, target 1.5R. Best variant **+2.2% APY**, others negative (−5.7%/+2.2%/−12.1%).
- *Setup B pullback*: close>50SMA>200SMA; low touched 20-EMA within 5 bars; reversal candle (close>open, >prior close, upper half of range); stop-buy at its high; stop = 5-bar low; 50% at 2R, trail 20-bar low. 4H: 339 trades, +2.8% APY but **−64.4% DD**; 1D +2.9% APY.
- *Bull Spring*: BTC 4H, BBWP compression + 20-bar-high breakout, 5% fixed stop, exit at first BBWP>80. 73 trades, **−1.5% APY**; avg win +1.23% vs avg loss −2.04% (inverted asymmetry).
- *Bear Edge*: short BTC into the weekend, 1R stop / 1R target. 344 trades, **+0.8% APY, −20.3% DD**; the Thu-Sat-only variant −1.3%.
- *Funding-rate carry* (long spot/short perp, thresholds on the 8h rate): best **+3.13% APY**, below USDT lending.
- *Apex with pyramid* (540-bar/90-day high, 4 units at +1N, 2×ATR trail, 5% catastrophe stop): P1 +121.6% APY → P2 **−0.2% APY**.
**Source:** EstebanSP23, same repo, `3_dead_strategies/*/README.md`. MIT.
**Evidence:** Binance, 2022-01 → 2026-05 (~4.3-4.4y), 0.10%/leg, slippage 0, funding not modeled. Each folder has a trade-log CSV.
**Critique:** the kills are against a *lending* benchmark, so some are "not worth it" rather than strictly losing; the 4H/1H results are the informative part (both cost-driven). One 2022-26 window only.
**Survives costs?** These are exactly cost/frequency failures — the 1H→4H→1D monotonic gradient is the useful law (see item 5). Our SOL CFD cost (~1.0%/round trip on ~$112) is ~5× the 0.20% they already found fatal, so all of these are doubly dead on SOL.
**Next step:** treat as a blocked family — do not bring breakout-from-compression, MA-pullback-continuation, 1H mean-reversion, crypto weekend shorts, or funding carry at retail costs; use the numbers as our prior.

## 3 · LEAD · Weekly walk-forward rotation, BTC + ETH 4H (net of costs and real funding)
**Rules:** each Monday 00:00 UTC, rank a fixed zoo of 24 simple configs — MA-cross trend (long/short/long-only/short-only), channel breakouts, oscillator/band mean-reversion, and cash — by **trailing-30-day Sharpe on 4H bars net of costs and funding**. Trade the equal-weight average of the top 3 for the next week out-of-sample; if nothing scores positive, hold cash. Scale to a 50% annualised volatility target, 1.5× cap. Costs **0.15%/side on the net position delta** + real timestamped Binance funding events. Exact config parameters are redacted.
**Source:** AKzar1el, "A walk-forward crypto system, and the seven ideas it killed" — https://github.com/AKzar1el/walk-forward-crypto (MIT case study; strategy source withheld).
**Evidence:** paper-traded Jan 2024 → Jun 2026. Full period **+144.5% (+44.2%/yr, Sharpe 1.20 ± 0.64, max DD −28.0%)** vs hold BTC +46.0% / ETH −27.8%. Frozen-year replays: 2024 +16.5% (DD −28.0%, Sharpe 0.60), 2025 +54.5% (−11.9%, 1.52), 2026 YTD +45.1% (−21.3%, 2.25). Number ledger in `docs/NUMBERS_LEDGER.md`.
**Critique:** 2026 is the development period — 108 settings were tried on it and only 25% profited (median −18%); the 2.25 Sharpe has SE ±1.5; changing refit weekday moves yearly results by tens of points; 2024 badly lagged buy-and-hold. Configs not published → not directly codeable.
**Survives costs?** The only crypto source found that charges both sides (0.15%/side) and real funding, so the evidence is cost-honest; but it is BTC/ETH, not SOL, and un-replicable without the 24 configs.
**Next step:** rebuild the 24-config zoo and test the weekly top-3 rotation on ETHUSD (and SOLUSD) H4 with our costs and swaps — it is the method, not the (hidden) configs, that is testable.

## 4 · RULE · Seven tested-and-killed 4H-crypto overlays, with numeric penalties
**Rules/facts (deltas vs the shipped system, points of yearly return):**
1. Refit daily instead of weekly: **−33.7 / −40.9 / −25.9** (2024/25/26) — a 30-day ranking barely changes in a day; daily refits just churn costs.
2. **Daily bars instead of 4h: −11.8 / −45.7 / −14.8** (a 30-day window = 30 observations, too few to rank 24 configs; exits lag).
3. Drawdown kill-switch (go flat after X% DD): **the worst idea tested**, up to −43 pts (2026); flipped 2025 +41% → −12.6% — crypto draws down in V-reversals, so it sells the bottom.
4. Drawdown-triggered emergency refits: tight ones fire at local bottoms (−22 pts, 2026); loose ones never fire.
5. Adding sentiment/positioning candidates (Fear & Greed, funding-positioning): **−13.6 / −22.8 pts** — more candidates make the ranking easier to fool.
6. Fixed leverage ≥1.5×: every configuration eventually zeroed the account (mostly 2020-03-12) — leverage without vol-scaling is a countdown.
7. "Size the winners": across 126 weeks the hit rate is 52% and six confluence overlays failed to beat a flat cap — no measurable predictor of winning trades.
Also: adding SOL/BNB/XRP/DOGE books (equal weight) collapsed the development year from +45% to ~flat ("weak books steal capital from strong ones").
**Source:** AKzar1el, same URL, "The graveyard" + engineering notes. MIT.
**Evidence:** per-year deltas 2024-2026 (2024/2025 were clean frozen replays, 2026 was the development year); the fixed-leverage study used intraday liquidation simulation.
**Critique:** deltas come from a redacted system over few years; single-year numbers move with the refit weekday. Directional, not precise.
**Survives costs?** These are cost/friction and regime-timing effects, i.e. already net-of-cost findings — directly usable as anti-filters.
**Next step:** use as filters/anti-filters on our ETH/SOL H4 book: prefer 4h over daily, no drawdown kill-switch, no fixed leverage, no extra candidate signals.

## 5 · RULE · The timeframe/fee-drag law for crypto, and reusable cost + funding + data-QC engineering
**Rules:** the *same* signal produced +4.3% APY on 1D, +6.0% on 4H and −34.2% on 1H (Setup A) because ~0.20% round-trip fees × trade count dominate: you need a per-trade edge ≳0.5R at 4H and ≳2R at 1H to survive. Engineering worth reusing: (a) charge 0.10% (taker) per leg on every leg including partial exits; (b) fill at the next bar's open after the signal; (c) apply **real, timestamped, interval-aware funding events** to the bar containing them (Binance changed its funding formula on 18 Sep 2025 to variable 1/2/4/8h — a fixed 8h accrual is now wrong); (d) data QC — floor liquidation marks to index-style prices (a $0.0001 print on 2020-03-12 falsely liquidates unlevered backtests), expect 8 maintenance gaps in 2018-20 4H data (none after 2023), and cross-check a second venue (Binance vs OKX closes agree to a median 0.6 bp).
**Source:** EstebanSP23 (`3_dead_strategies/setup_a_1h_pyramid/README.md`) and AKzar1el ("Engineering notes").
**Evidence:** 1D 47 trades +4.3% APY vs 4H 250 trades +6.0% vs 1H 904 trades −34.2% APY (identical signal, identical 35-36% win rate); funding-formula date and QC numbers as above.
**Critique:** 0.10%/leg is Binance perp-taker; our ETH/SOL CFD spreads are wider, and SOL's is extreme, so the hurdle here is a floor, not our true cost.
**Survives costs?** It *is* a statement about costs; it names our binding constraint (SOL's 0.5 spread on ~$112).
**Next step:** adopt the fee-drag screen (reject any crypto rule whose per-trade net edge < 0.5R at 4H) and the interval-aware funding + data-QC routines in the crypto backtest harness.

## Good places for future searches
- https://github.com/EstebanSP23/crypto_systematic_research : honest BTC/ETH/SOL backtests (4H/1H/1D) with committed trade CSVs, walk-forward split, sensitivity grids and a documented kill list; 0.10%/leg fees. Best crypto surface found.
- https://github.com/AKzar1el/walk-forward-crypto : 4H BTC/ETH weekly walk-forward with real costs + funding and a numeric graveyard; configs redacted but method + numbers ledger.
- https://github.com/koriyoshi2041/momentum-backtest : cost-decomposition diagnostic — 1-min momentum scalping +26% at zero cost vs −91% at taker fees; useful "is the signal edge bigger than cost drag" tool.
- https://github.com/FarisZnf/Production-Grade-RSI-Momentum-Crypto-Trading-Strategy-with-Advanced-Statistical-Validation : ETH/SOL/BNB 4H RSI+ADX with committed data and walk-forward (not brought — failed RSI-momentum family).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `apex_180d_breakout` (strategy): Imported: `strategies/apex_180d_breakout/v1.tsf.yaml`, untested; the Lab tests it by itself
