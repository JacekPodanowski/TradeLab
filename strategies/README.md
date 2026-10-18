# The strategy library

One folder per family, one file per version (`<family>/v<N>.tsf.yaml`). Format: [docs/STRATEGY_FORMAT.md](../docs/STRATEGY_FORMAT.md). Check everything with `tradelab validate`. Files from other people go to `_inbox/`, which nothing loads until you review and move them. Families that failed go to `archive/` (`tradelab archive`, its `ARCHIVE.md` says why): never loaded, backfilled, evolved or traded.

These are starting hypotheses: a mix of edges, all intraday or short-term. The Lab and the Executor find out which ones work after costs.

| # | Family | Edge | Markets | Timeframes | Flat EOD | Basis |
|---|---|---|---|---|---|---|
| 1 | `london_breakout` | Breakout of the Asian range at the London open | EURUSD, GBPUSD, XAUUSD | M5, M15 | yes | Classic FX session breakout |
| 2 | `index_orb` | 5-min opening range at the NY open, first candle's direction, 10R or close | NAS100, US30 | M5 | yes | Zarattini, Barbon & Aziz (2023) |
| 3 | `intraday_momentum` | First half hour predicts the last half hour | NAS100, US30 | M5, M15, M30 | yes | Gao, Han, Li & Zhou (2018), JFE |
| 4 | `vwap_reversion` | Fade ±2σ moves from VWAP when ADX is low | NAS100, US30, XAUUSD | M5, M15 | yes | Intraday VWAP mean reversion |
| 5 | `rsi2_reversion` | RSI(2) pullbacks with the H1 trend | EURUSD, GBPUSD, USDJPY, AUDUSD | M15, M30, H1 | yes (before rollover) | Connors & Alvarez |
| 6 | `ema_pullback` | Pullback to EMA20 inside an EMA stack, ADX filter | XAUUSD, NAS100, BTCUSD, EURUSD, XTIUSD | M15, M30, H1 | no (max 16 h) | Trend continuation |
| 7 | `donchian_trend` | 20-bar breakout, chandelier ATR trail | BTCUSD, ETHUSD, XAUUSD, XTIUSD | M30, H1 | no (max 48 h) | Turtle-style, shortened |
| 8 | `squeeze_breakout` | Bollinger inside Keltner, then expansion | XAUUSD, GBPUSD, NAS100, BTCUSD, XTIUSD | M15, M30, H1 | yes | Volatility-compression breakout |
| 9 | `pdh_pdl_sweep` | Sweep of the previous day's high/low, close back inside | EURUSD, GBPUSD, XAUUSD, US30 | M5, M15 | yes | Liquidity sweep / false breakout |
| 10 | `supertrend_adx` | Supertrend flip plus ADX, the line as trailing stop | BTCUSD, ETHUSD, NAS100, XAUUSD, XTIUSD | M15, M30, H1 | no (max 48 h) | Volatility-stop trend following |

All 10 are **general** strategies. `london_breakout_au` is a hand-made **adjusted** example (gold only) that trades XAUUSD head-to-head against the general one. Every symbol × timeframe is its own track: v1 lists 95 tracks.

**Symbol policy** ([control/symbols.yaml](../control/symbols.yaml)): only **XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD and XTIUSD (WTI oil)** trade and get researched. Tracks on other symbols in these files (US30, ETHUSD, AUDUSD) are skipped, which leaves **79 active tracks**. Adding a symbol later is one line in the policy.
