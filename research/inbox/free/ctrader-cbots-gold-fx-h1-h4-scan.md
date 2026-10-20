# ctrader-cbots-gold-fx-h1-h4-scan
Searched: ctrader.com Store (/bots, /products/<id>, product-list pages) for XAUUSD, EURUSD, GBPUSD, USDJPY cBots on H1/H4 with published rules. Result: 5 items. Blocked or empty sites: ctrader.com/algos (404, the old catalogue URL), the EURUSD H1 FTMO/Safe listing product page variants (rules split across screenshots).

## 1 · STRATEGY · EURUSD H1 Safe Bot — EMA21/55 trend on the SMA200 side with RSI21
**Rules:** symbol EURUSD, timeframe H1. Trend filter: price on the correct side of SMA(200) (long above, short below). Entry: EMA(21)/EMA(55) relationship in that direction (coded as a cross/relationship) with RSI(21) on the same side (long RSI>50, short RSI<50). One position at a time, max 3 entries/day. Fixed management in pips: SL 21, TP 83, break-even 15, trailing 34. Risk 0.5%/trade, max lot 1.5. Vendor backtest adds commission and swap.
**Source:** rzadroga30 / "EURUSD H1 FTMO Safe V5" (EURUSD H1 Safe Bot), https://ctrader.com/products/5849
**Evidence:** EURUSD H1, 2020-01-01 → 2024-12-31, 10,000 start, 150 trades, PF 2.01, 58.67% win rate, 3.31% balance DD / 3.87% equity DD, costs shown (commission -244.82, swap -27.59). Single in-sample period, no out-of-sample or live track record on the page.
**Critique:** Only ~30 trades/year over 5 years — a small sample that one or two lucky trend years can carry; PF 2.01 with 58.67% win rate at 83/21 pip (≈4:1) winners means the record leans on a few big winners. The EMA21/55 trigger is not spelled out on the page, so the coded entry is the standard reading, not a verbatim transcription. No forward test.
**Survives costs?** Plausible but unproven: costs on EURUSD are 0.00011 round trip (≈1.1 pip) against a 21-pip stop, ~5% of risk — well inside the 4× rule, so the brackets are wide enough to survive; the question is whether the signed trend edge is real or a 5-year artefact.
**Next step:** Import the draft and run 3Y/10Y; check the false-discovery correction for the many near-identical "Safe Bot" re-listings, and whether the edge is long-only or symmetric.
**File:** strategies/eurusd_h1_safe_bot/v1.tsf.yaml

## 2 · LEAD · DoItMultiStrategyPro — seven H1 slots on gold and yen crosses
**Rules:** symbol/timeframe: 4 × XAUUSD H1, 2 × USDJPY H1, 1 × GBPJPY H1. Common framework only: stop entries placed beyond recent highs/lows, ATR-based SL/TP, break-even and trailing, pending-order expiry, 01:30–23:30 server window, max 2 trades/day, end-of-day flatten, no grid. Per-slot entry conditions are not published.
**Source:** DoItTrading / "DoItMultiStrategyPro", https://ctrader.com/products/5573
**Evidence:** Per-slot tick backtests, Jan 2024 → Sep 2026: XAUUSD A 115 trades PF 1.54 DD 5.9%; B 87/1.38/6.6%; C 75/1.67/6.3%; D 81/2.48/5.4%; USDJPY A 138/2.15/4.7%; B 95/1.80/4.4%; GBPJPY 99/1.84/4.6%. A free single-module variant is offered at doittrading.com/free-gold-ea/.
**Critique:** Transparent, cost-aware, several slots, tick data — but the entry logic per slot is withheld, so none of it is codeable as written; the ~21-month window flatters trend systems.
**Survives costs?** Unknown until the entries are known; the disclosed DD and trade counts are small enough that costs materially matter.
**Next step:** Pull the free gold module (doittrading.com/free-gold-ea/) as the one testable fragment; otherwise watch for a rules release.
**File:** none (entry rules not published)

## 3 · LEAD · AlgoTrade — XAUUSD H1 adaptive breakout with pending stop entries
**Rules:** XAUUSD H1; pending stop orders beyond structure that require continuation to fill; adaptive parameters; maximum hold 8h; cost model disclosed (fixed 1-pip spread, no commission). Exact structure definition not published.
**Source:** westbrown254 / "AlgoTrade", https://ctrader.com/products/5267
**Evidence:** Backtest Oct 2025 → Sep 2026: 123 trades, PF 2.08; a Myfxbook forward record is linked. One-year window only.
**Critique:** Honest cost disclosure is a plus, but a single 12-month window with ~123 trades and no published level definition cannot be reproduced; breakout systems on gold are also in known.md's failed breakout lines.
**Survives costs?** Gold costs 0.32 price units round trip; a 1-pip (0.10) spread assumption understates our slippage of 0.1, so PF 2.08 is optimistic.
**Next step:** None unless the level rule is published; keep as a lead.
**File:** none (rules not exact)

## 4 · LEAD · King Of Gold — XAUUSD H1 structural stop entries with circuit breakers
**Rules:** XAUUSD H1 only; pending stop at a "structural criteria" level, cancelled if unfilled the same candle; N-candle review; circuit breakers (daily loss etc.). The structure definition and N are not published.
**Source:** (author not shown on the fetched page) / "King Of Gold", https://ctrader.com/products/5528
**Evidence:** Stated 64.8% win rate, PF ≈2.38, max DD 22.39%, $3,500 account; period and exact sample not stated.
**Critique:** High win rate with a large 22.39% drawdown is the classic small-target/large-stop or averaging profile — the page gives no trade count, dates, or cost model, so it cannot be checked. "Structural criteria" is not codeable.
**Survives costs?** Cannot be judged without the level rule and the target/stop ratio.
**Next step:** Revisit only if the structural rule and full stats are published.
**File:** none (rules not exact)

## 5 · LEAD · Sentinel Swing (XAUUSD) — H1/M15/M10 preset swing cBot
**Rules:** Primary symbol XAUUSD, timeframes M10/M15/H1 (H1 preset "H1 Balanced"). Rule-based swing: candlestick/momentum eligibility, "quality and confluence gates", EMA/RSI/ADX/ATR and regime filters, supply-and-demand and higher-timeframe alignment, London/NY sessions, spread controls, SL/TP, break-even, trailing, holding-period and weekend controls. Named presets are locked; exact thresholds are not published.
**Source:** Sentinel_Trading_Systems / "Sentinel Swing (XAUUSD)" v1.5, https://ctrader.com/products/4593
**Evidence:** Vendor-shown 41.3% ROI, PF 2.18, max DD 22.52%, backtested on FxPro with up to 1:500 leverage; a demo build is included for evaluation. No period, trade count, or cost breakdown shown.
**Critique:** The H1 preset fits our scope and the filter stack is named, but every threshold is hidden behind "gates", so nothing is codeable. High headline PF with 22.5% DD and no disclosed sample again cannot be verified. (Its sibling Sentinel Sterling is GBPUSD M30 — out of timeframe scope.)
**Survives costs?** Unknown; the martingale-free framing is a plus but there is no trade-level evidence.
**Next step:** Request/buy the demo and read the parameter sheet; not testable from the page alone.
**File:** none (thresholds not published)

## Good places for future searches
- https://ctrader.com/bots: the live cBot catalogue (the old /algos URL 404s); filter by symbol and timeframe, then open /products/<id>.
- https://ctrader.com/product-list/best-xauusd-trading-robots and .../best-gbpusd-trading-robots, .../best-usdjpy-trading-robots: curated lists, useful to enumerate candidates (many are still marketing-only).
- https://doittrading.com/free-gold-ea/: a free XAUUSD module of DoItMultiStrategyPro — the only fragment of item 2 likely to carry readable rules.
- GBPUSD on H1/H4 remains thin: no cBot on the Store published exact H1/H4 GBPUSD rules in this scan (the GBPUSD hits were M15/M30, out of scope).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `eurusd_h1_safe_bot` (strategy): Imported: `strategies/eurusd_h1_safe_bot/v1.tsf.yaml`, untested; the Lab tests it by itself
