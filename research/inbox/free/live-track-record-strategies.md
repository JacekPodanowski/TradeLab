# live-track-record-strategies
Searched: Myfxbook, Darwinex, MQL5 Signals, prop-firm published systems for verified live track records ≥1 year on XAUUSD, NAS100, EURUSD, GBPUSD, USDJPY, BTCUSD, XTIUSD. Result: 8 items. Blocked or empty sites: MQL5 signal detail pages require login for full trade history; Darwinex DARWIN pages need registration for monthly breakdown.

## 1 · STRATEGY · Aurum EA Lab — Volatility Breakout on XAUUSD (4 variants)
**Rules:** Volatility breakout entries on XAUUSD (gold). Four live strategies (Aurum I–IV) with different parameter sets. All trade XAUUSD only. Exact entry/stop/target rules not published; vendor describes "volatility breakout" logic. Timeframe not disclosed (likely M15–H1 given trade counts). Session: 24/5 implied.
**Source:** Aurum EA Lab, "Live results", https://aurumealab.com/results (read 2026-10-06)
**Evidence:** Four independently verified MyFXBook accounts, real money, net of spread/commission/swap. Aurum I: 23 months, 851 trades, +295% total, +6.3%/mo, 16.8% max DD, PF 2.33, 71.9% win. Aurum II: 35 months, 722 trades, +589%, +5.6%/mo, 31.9% max DD, PF 1.55, 57.8% win. Aurum III: 21 months, 397 trades, +122%, +3.9%/mo, 25.8% max DD, PF 1.41, 51.9% win. Aurum IV: 8 months, 443 trades, +26%, +3.1%/mo, 8.6% max DD, PF 1.34, 64.8% win. Accounts funded $1k–3k at high leverage.
**Critique:** Small account sizes ($1k–3k) at high leverage — percentage returns may not scale. Shortest track is only 8 months (below 1-year threshold). All four are XAUUSD-only, so correlated market risk. Vendor licenses strategies, doesn't author them; logic not disclosed. "Volatility breakout" is a known family (ORB-adjacent) — check failed.md for overlap.
**Survives costs?** Yes — returns are net of spread, commission, swap per vendor. But high leverage on small accounts inflates % returns; absolute PnL in cents (USC) on cent accounts.
**Next step:** Request MyFXBook verification links for each Aurum strategy. Test volatility-breakout logic on XAUUSD M15/H1 with TradeLab cost model (spread+commission+swap+slippage). Check if Aurum I/II/III rules differ meaningfully or are just parameter permutations.

## 2 · STRATEGY · Golden Forex Scalping — Multi-Signal XAUUSD Scalper (MT5)
**Rules:** Multi-signal scalping on XAUUSD, 24 hours/day, 5 days/week. Four risk modes: Conservative (10–25%/mo target), Aggressive (30–60%), Skyrocket (50–150%), Prop Firm (4–8% within challenge rules). Every trade has hard SL/TP. No martingale, grid, or averaging down. Timeframe: M5 implied. Session: Asian, London, NY all traded. Broker protection shield hides SL/TP from broker.
**Source:** Golden Forex Scalping, https://goldenforexscalping.com/ (read 2026-10-06); MyFXBook accounts: https://www.myfxbook.com/members/Goldenforextools/golden-forex-scalping--live/11956607 and https://www.myfxbook.com/portfolio/golden-forex-scalping--growth/11929329
**Evidence:** Two live MyFXBook-verified accounts. Account 1 (MH Markets, 1:2000, cent): +41.45% total, 13.76%/mo, 7.21% DD, updated Feb 2026. Account 2 (Vantage, 1:1000, cent): +113.56% total, 11.04%/mo, 12.33% DD. Both show deposits/withdrawals, absolute gain +15%/+4%. Trade frequency not published on landing page.
**Critique:** Cent accounts (USC) with extreme leverage (1:1000–1:2000) — % gains are on tiny nominal capital. "70–150% monthly" marketing claims are aggressive-mode targets, not verified averages. No trade-level data visible without opening MyFXBook. Strategy logic is "multi-signal" — vague.
**Survives costs?** Claims net of costs; cent accounts have wider spreads in pips but smaller absolute cost. Need to verify MyFXBook cost model (spread charged both sides? commission? swap?).
**Next step:** Open both MyFXBook links, export trade history, compute expectancy in $/trade after round-trip costs. Check if Conservative mode meets 10–25%/mo with <10% DD on standard-account spreads.

## 3 · STRATEGY · Trading Bridge — XAUUSD High-Frequency Scalper (Copy Trading)
**Rules:** Automated XAUUSD scalping, avg trade duration 26 minutes, 481 trades in 12 months. Longs 82% win (92/111), shorts 74% win (277/370). Profit factor 4.06, max DD 3.29% (MyFXBook daily), expectancy 142.8 pips ($1.43). All months profitable. Copy-trading via XM Global or Vantage.
**Source:** Trading Bridge, https://tradingbridge.trading/ (read 2026-10-06); MyFXBook verification link on site.
**Evidence:** 12-month verified track record, 481 trades, +89.22% total, 5.49%/mo, 77% win rate, PF 4.06, 3.29% max DD. Gross returns of single real account; copied results differ due to spread/slippage/latency/copy ratio.
**Critique:** MyFXBook daily DD may understate intraday peak DD. 26-min hold = high-frequency scalping — very sensitive to spread widening, slippage, execution latency. Copy-trading adds another layer of slippage. "All months profitable" over 12 months is a red flag (no red months = possible hidden risk or curve-fit).
**Survives costs?** Gross returns only; copy-trading costs (spread mark-up, commission, latency) will reduce PF significantly. 26-min trades need tight spreads (<15 pips XAUUSD) to keep cost <20% of target.
**Next step:** Get MyFXBook trade list, simulate with TradeLab cost model (round-trip spread+commission+slippage). Check session distribution — are trades concentrated in London/NY overlap? Verify no martingale/grid via MAE/MFE analysis.

## 4 · STRATEGY · Darwinex DARWIN XFX (@Orca) — Multi-Asset Trend/Flow (4 years)
**Rules:** DARWIN XFX replicates trader @Orca across Forex, Indices, Commodities CFDs. Risk standardised by Darwinex Risk Engine to 6.5% monthly VaR (95%). 8,180 trades, avg duration 22H28M, 65.95% win rate. Inception 08/11/2022. Not a single strategy but a trader's discretionary/systematic mix.
**Source:** Darwinex, https://www.darwinex.com/invest/XFX (read 2026-10-06)
**Evidence:** 4-year track record, +69.18% total, 14.05% annualised. $3.1M AuM, 15 investors. Darwinex FCA/CNMV regulated, risk engine standardises position sizing. Gross returns before 1.2% mgmt fee + 20% perf fee.
**Critique:** Risk-standardised returns — not the trader's raw PnL. 22H avg hold = swing/position trading, not intraday. Multi-asset makes attribution hard. Fees (1.2%+20%) eat most alpha for investors. Trader identity (@Orca) anonymous; logic unknown.
**Survives costs?** Darwinex execution costs included; investor fees on top. For TradeLab, the raw trader track record (pre-risk-engine) is what matters — not published.
**Next step:** Search for @Orca's raw signal account on MQL5/MyFXBook. Darwinex "discover" pages may list underlying strategy symbols/sessions.

## 5 · STRATEGY · MQL5 Signal: Goldtrade Pro ICM — XAUUSD Swing/Scalper Mix (3 years)
**Rules:** XAUUSD only, 744 trades over 1089 days (3 years). Avg hold 10 hours. 7 trades/week. Long bias (68% longs). Profit factor 1.59, max DD 26.68% (balance), 31.95% relative DD. No grid, no martingale, SL on every trade. Algo trading 94%. Monthly growth 1.37%, annual forecast 16.58%.
**Source:** MQL5 Signal #2084890, https://www.mql5.com/en/signals/2084890 (read 2026-10-06)
**Evidence:** Live signal on ICMarkets, 1:500 leverage, real money. 657% total growth since 2023. Recovery factor 2.81. Max consecutive losses 10 trades (-$1,124). Best trade +$609, worst -$401.
**Critique:** 26.68% max DD is high for prop-firm compatibility. 10-hour avg hold spans sessions — overnight swap costs apply. 94% algo but 6% manual/discretionary? Signal subscription 39 EUR/mo.
**Survives costs?** MQL5 signal stats include spread/commission from ICMarkets. Swap on 10H holds not separately shown. PF 1.59 is modest after costs.
**Next step:** Export full trade history via MQL5 API or subscriber access. Map trades to sessions (Asian/London/NY) to see edge distribution. Check if 10H hold is consistent or bimodal (scalp vs swing).

## 6 · STRATEGY · Apex Drawdown Zero — GBPJPY & EURUSD Prop-Firm EA (Live Verified)
**Rules:** Prop-firm EA for GBPJPY and EURUSD on MT5. Designed for drawdown control. Exact rules not public; marketed as "Apex Drawdown Zero".
**Source:** MQL5 Blog post by developer, https://www.mql5.com/en/blogs/post/768819 (2026-04-09)
**Evidence:** Two live MyFXBook-verified accounts. Account 1: +106% total, 0.39% DD, PF 3.56, $600 start. Account 2: similar. Both real money, publicly verified.
**Critique:** $600 account — tiny. 0.39% DD over 106% gain implies very few trades or wide stops with tiny position sizing. Blog post is promotional; no trade list, no hold time, no session data. "Prop firm EA" often means tight daily DD limits but not necessarily robust edge.
**Survives costs?** MyFXBook verified includes broker costs. But micro-account sizing may get preferential spreads.
**Next step:** Find the MyFXBook links from the blog. Verify trade count, avg hold, session distribution. Test if GBPJPY/EURUSD rules are portable to XAUUSD/NAS100.

## 7 · NOT-TO-TRADE · TIMETOSHINE — Discretionary XAUUSD (Failed Live Track)
**Rules:** Hand-placed entries by team, software manages grids/TPs. XAUUSD on Pepperstone cTrader. Macro context, gold structure, news calendar, DXY/US10Y cross-asset signals. Structured grid management, anchor TPs, news blackout windows, balance-proportional sizing. Profits withdrawn at milestones.
**Source:** TIMETOSHINE, https://timetoshineofficial.com/ (read 2026-10-06); MyFXBook public.
**Evidence:** Launched Jun 1, 2026. 61 days live, 230 trades closed. Total return -95.0%. Win rate 82.2% (189W/41L), PF 4.22. Jun 2026: +108.8% (131 trades). Jul 2026: -97.6% (99 trades). One bad month wiped the account.
**Critique:** Classic "high win rate, blowup risk" profile. Grid/martingale-like position management (anchor TPs, structured grid) concealed by high win rate until correlated loss sequence. 61 days is not a 1-year track record — included as a warning.
**Survives costs?** No — -95% in 2 months.
**Next step:** Do not test. Use as case study: high win rate + grid management = eventual ruin. Add to failed.md pattern "grid disguised as discretionary".

## 8 · LEAD · Tahsin Investments Co. (TIC) — Multi-Strategy Portfolio (Claims Verified)
**Rules:** Multiple active strategies across XAUUSD, EURUSD, GBPUSD, USDJPY, BTCUSD, NAS100, XTIUSD. Claims MyFXBook verification for each. No individual strategy rules published on landing page.
**Source:** TIC Results, https://tahsininvestmentsco.com/results (read 2026-10-06)
**Evidence:** Claims "Verified on MyFXBook", transparent track record. Lists cumulative return +216% across strategies. No per-strategy trade count, DD, hold time, or session data visible without clicking through to MyFXBook.
**Critique:** Aggregated portfolio return — hides individual strategy performance. Marketing site for managed accounts/performance fees (30%). No direct MyFXBook links found on page.
**Survives costs?** Unknown — no trade-level data.
**Next step:** Click "View on MyFXBook" for each active strategy. Extract per-symbol verified tracks. Prioritise any with ≥1 year, ≥100 trades, net-of-costs data.

## Good places for future searches
- https://aurumealab.com/results — 4 XAUUSD volatility-breakout strategies with 8–35 month MyFXBook verified tracks; net-of-cost returns published.
- https://goldenforexscalping.com/ — 2 XAUUSD live MyFXBook accounts (cent, high leverage); need trade-list export for cost analysis.
- https://tradingbridge.trading/ — 12-month XAUUSD scalper, 481 trades, 26-min hold, PF 4.06; MyFXBook verified.
- https://www.darwinex.com/invest/XFX — 4-year multi-asset DARWIN, 8,180 trades, 22H hold, risk-standardised; need raw trader signal.
- https://www.mql5.com/en/signals/2084890 — 3-year XAUUSD signal, 744 trades, 10H hold, PF 1.59; MQL5 verified.
- https://www.mql5.com/en/blogs/post/768819 — Apex Drawdown Zero GBPJPY/EURUSD prop-firm EA, +106%, 0.39% DD; find MyFXBook links.
- https://tahsininvestmentsco.com/results — Multi-symbol portfolio claiming MyFXBook verification; need per-strategy drill-down.
- https://www.darwinex.com/discover — DARWIN leaderboard (ERQ, LVS, THA) with 7–10 year tracks, investor capital; filter by symbol/session.