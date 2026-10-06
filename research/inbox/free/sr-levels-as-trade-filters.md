# sr-levels-as-trade-filters
Searched: GitHub (ORB / S-R backtest repos), web (ORB filter studies, prior-day-level studies, PDH/PDL signal tests). Result: 5 items. Blocked or empty: SSRN (403 on the ORB paper abstract 4729284); GitHub searches for "prior day high low breakout" and "orb prior day" returned nothing.

## 1 · LEAD · ORB retrace to volume-profile levels — levels as entry, stop and target (NQ, 2021–2026)
**Rules (as coded):** ORB = 09:30–09:45 ET (15 m). Volume Profile (VAH, POC, VAL) computed from ORB bars. Direction = first post-ORB 1 m bar to close beyond ORB high (long) / low (short). Breakout must exceed the ORB extreme by a threshold of 10–30 % of ORB size, confirmed by close. After confirmation, wait for retrace to a VP level: long enters when low ≤ VAH/POC/VAL; short when high ≥ VAL/POC/VAH. Entry = level ± spread. Stop = ORB extreme, opposite VP extreme, or POC, ∓ stop buffer. Target = ORB extreme + 1.0× ORB size. EOD force-close, entry cutoff, 1 % risk/trade. Engine also tags every trade with multi-timeframe swing-structure alignment (15 m/1 h/4 h/1 d bullish/bearish vs trade direction), 30-day ADR, prior-day NR7, overnight gap %.
**Source:** dws-data/nas-orb-backtester, https://github.com/dws-data/nas-orb-backtester (README, `strategies/orb_retrace.py`, `backtest/engine.py`, `backtest/swing_tracker.py`)
**Evidence:** NQ 1 m (Databento), 2021–2026, 278 trades (198 long / 80 short). Long: 42.9 % WR, +0.417R expectancy, +13.8R/yr. Short: 42.5 % WR, +0.558R, +7.4R/yr. No PF/Sharpe published. Costs: spread = `orb_size × spread_pct` and stop buffer = `orb_size × stop_buffer_pct`, but the actual pct values live in `instruments/config.py`, which is **not published** — cost values unknown. No commission/swap. No OOS split.
**Critique:** cost values unknown (config missing from repo); NQ futures, not our CFD; variant grid (5 thresholds × 3 entry levels × 3 stop types) with no multiple-testing correction; R-unit expectancy only.
**Survives costs?** Unknown — must re-run with our cost model. +0.42R/+0.56R expectancy is modest; on NAS100 CFDs the round-trip cost may eat a large share.
**Next step:** replicate on NAS100 M1 with our costs; A/B the VP-level entry vs plain ORB breakout; test the swing-structure alignment tag as a standalone level filter.

## 2 · NOT-TO-TRADE · Prior-day high/low levels as trade signals (SPY, 25 years)
**Rules:** three signal types on daily bars: (a) PDL flush-and-recovery — intraday low < yesterday's low, close back above it; (b) PDH support — open above yesterday's high, dip below, close back above; (c) PDH breakout — was below yesterday's high, touches it, closes above. Forward returns at 1/5/10 days vs all-day baseline, winsorized at 1st/99th percentile.
**Source:** Shibui Finance, https://shibui.finance/spy-flush-recovery-backtest
**Evidence:** SPY daily, Jan 2000–present, 6,692 days. Baseline: +0.03 % 1d, 54.1 % WR. PDL recovery: 1,441 signals, +0.04 % 1d, 54.0 % WR. PDH support: 612 signals, 0.00 % 1d, 53.3 % WR. PDH breakout: 1,071 signals, −0.02 % 1d, 52.7 % WR — below baseline at every horizon. No edge at any horizon for any variant.
**Critique:** daily bars, not intraday; SPY not our symbols; signals are standalone, not ORB-entry filters; no costs (moot — edge is zero).
**Survives costs?** No — there is no edge to survive.
**Next step:** drop the standalone signal. Worth one test of the *filter* version: ORB entries that also clear the prior day's high/low vs those that don't, on our intraday data — but expect nothing given this result.

## 3 · LEAD · ORB "Buy Easier & Sell Easier Day" filter — a range-position level filter (250 stocks, 2005–2010)
**Rules:** 30-min ORB (09:30–10:00). Long if close > OR high after 10:00; short if close < OR low. Filter: "Buy easier & sell easier day" condition (Bysshe concept — the day opens in a position that favours the trade direction). Volume ≥ 1.3× the 10-bar average. Entry at OR high +1 pt / OR low −1 pt. EOD exit. $8 commission/trade, $25k trade size.
**Source:** WPI ECON_MQP revised, https://digital.wpi.edu/downloads/9z9031261 (TradeStation backtest, 250 US stocks screened, 22 selected)
**Evidence:** 5 years (2005–2010). Filter alone: PF 1.05 → 1.26, net profit +200.6 %, trades −40.4 %. Adding volume filter: profit +37.9 %, trades −10.75 % ("the trades that were excluded are mostly the losing ones"). Final strategy: all 22 stocks profitable, average PF 1.45, average net profit $7,028 → $32,976 (+369 %). Commission included.
**Critique:** US stocks, not FX/index CFDs; 2005–2010 regime; 22-stock selection bias (screened from 250); no OOS; the exact operational definition of "buy easier day" is not fully spelled out in the paper (it is Bysshe's concept).
**Survives costs?** Yes on stocks with $8/trade — PF 1.45 after commission. Our CFD cost structure differs, but the filter's value (−40 % trades, +PF) is the transferable part.
**Next step:** operationalise "buy easier day" (e.g. for longs: open in the lower third of the prior day's range, or prior close below open) and test as an ORB filter on NAS100 / XAUUSD.

## 4 · LEAD · ORB with the prior day's ORB level as the trigger (NQ, 25 years)
**Rules:** baseline = classic ORB 08:30–09:00, buy stop at OR high, sell stop at OR low, stop at opposite side, flat at close. Improved = daily filter (details paywalled) + use the **prior completed day's ORB high/low** as the trigger level instead of today's; stop order at that level (if price is already beyond it, entry degrades to market-style); ATR-based exits; max 1 trade/day.
**Source:** Alpha Algo Trading Research, https://algotr.substack.com/p/from-the-lab-the-simple-day-trading
**Evidence:** NQ, 25 years. Baseline: $24,930 net, PF 1.07, 6,502 trades, WR 41.8 %, max DD $83,613. Improved: $192,390 net, PF 1.39, 1,425 trades, WR 45.61 %, max DD $22,744 (+672 % net profit). Monte-Carlo OHLC, parameter-permutation, alternative-timeframe and ES/YM transfer tests shown as images only.
**Critique:** costs not stated (commission/slippage unknown); daily-filter rules paywalled; robustness results are images, not raw numbers; no defined OOS period; Substack vendor.
**Survives costs?** Unknown — no cost model stated. PF 1.39 leaves some room, but must be verified.
**Next step:** test "enter when price breaks **yesterday's** opening-range extreme" on NAS100 M1 with our costs — the level-anchored ORB, without the paywalled daily filter.

## 5 · LEAD · ORB + prior structural level filter on FX — skip breakouts in "empty space" (28 pairs)
**Rules:** 15 m execution; daily trend filter (HH+HL or LH+LL); the opening range must print at a level the market already respects — prior daily resistance, or a zone left behind by an impulsive move where price has rejected before; skip the trade if the range prints in "empty space"; entry on a full-body close (≥60 % of the candle range) beyond the OR boundary in the trend direction; stop = opposite side of range + 2 ATR buffer; target = 1.5R or the next structural swing level; 1 setup per session.
**Source:** AsiaForexMentor (Ezekiel Chew), https://www.asiaforexmentor.com/opening-range-breakout-strategy/ — claims AFM Research Lab testing
**Evidence:** 2,444 trades, 28 FX pairs. Textbook ORB (no level filter): 97.7 % drawdown, $10,000 → $239. Filtered version: "clean edge", held up on 4 out-of-sample runs — but **no PF/WR/DD numbers published** for the filtered version.
**Critique:** vendor course material, unverified; the filtered version's numbers are not disclosed; "level the market already respects" is discretionary unless operationalised; no costs stated.
**Survives costs?** Unknown.
**Next step:** operationalise "range prints at a respected level" (e.g. OR high/low within 1 ATR of a prior-day high/low or a multi-touch swing level) and test on GBPUSD / USDJPY; A/B stop at next structural level vs fixed 2 ATR.

## Good places for future searches
- https://github.com/dws-data/nas-orb-backtester — VP-level ORB-retrace engine + swing-structure tracker + ADR/NR7/gap lookups; cost config missing from the repo.
- https://github.com/richardawr/mt5-candlestick-scanner-backtester — S/R context tagging (within 1 ATR of swing high/low), confluence scoring, structure-based SL placement, open-proximity SL/TP resolution (fixes a 2–5 % WR distortion); EURUSD M15 results JSON with 12,641 signals.
- https://github.com/laclance/go-sr — deterministic, no-lookahead S/R zone detection (Apache-2.0), nearest-level metadata, multi-timeframe aggregation; lift for our own level filters.
- https://pinescriptforge.com/ES/opening-range-breakout/backtest — prop-firm audit model ($4.50 RT commission + 1-tick slippage); ORB PF 1.52 on ES 2023–2026 (722 trades); also ranks Session High/Low Breakout (PF 2.06, 494 trades).
- https://whatdoesntwork.com/research/2026-opening-range-breakout-strategy/ — 5-min ORB retest on 5 stocks, 55 trades, −4.89 bps/trade after 2 bps round-trip costs; small but clean executable negative.
- https://digital.wpi.edu/downloads/9z9031261 — WPI ORB filter study (TradeStation, 250 stocks, 2005–2010); source of the "buy easier day" filter numbers.
- https://shibui.finance/spy-flush-recovery-backtest — 25-year SPY PDH/PDL study; the cleanest large-sample negative on prior-day levels.
