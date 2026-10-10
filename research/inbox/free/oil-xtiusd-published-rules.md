# oil-xtiusd-published-rules
Searched: GitHub repos/API (session TSMOM, leakage audits, oil seasonality, MA walk-forward), Journal of
International Studies, Quantpedia, quant blogs. Result: 5 items. Blocked or empty sites: TradingView /
pinescriptforge "CL Roll Yield Carry" (fabricated-looking, term structure), quantrocket calspread and
tosindicators (calendar spread, need the futures curve — not testable on spot XTIUSD).

Note: EIA inventory-day, opening-range, London/Asia-range, PDH/PDL, RSI(2), Donchian, VWAP, session edges
and fix windows are already failed lines (known.md) and are not re-brought here.

## 1 · STRATEGY · Crude-oil driving-season seasonal long (February–September)
**Rules:** XTIUSD. Enter long on the first trading day of February, exit at the start of October, so the
position is in the market February–September and flat October–January. No stop in the source (our file adds
an 8-ATR catastrophe stop). Held on H4 with D1 context.
**Source:** Arendas, Tkacova & Bukoven, "Seasonal patterns in oil prices and their implications for
investors", Journal of International Studies 11(2), 180-192, 2018,
https://www.jois.eu/files/12_547_Arendas%20et%20al.pdf
**Evidence:** WTI monthly futures, March 1983–December 2017 (417 months). Mean monthly return +3.22% March,
+3.58% April, +2.77% August, and −2.06% October, −2.70% November (Brent similar); differences across the two
half-years significant (Wilcoxon). Strategy A (oil February–September, US 6-month T-bills October–January)
compounded +4,334.8% for WTI vs buy & hold +106.3%; strategies B and C about +2,050%. In the 2009–2017
subperiod the ranking flips and the paper reports the March–April window (C, +115.2%) beating A (+95.3%) for
WTI. No costs, no roll modelled; the source itself warns buy & hold on futures is unrealistic to hold.
**Critique:** A monthly futures index with no roll and no costs, so the headline multiple is fictional; the
sample is 35 years of pre-2000 regimes; the winning window is not stable (C>A after 2008); our 10-year M1
history gives only ~10 seasonal observations, far too few to trust.
**Survives costs?** Trade count is tiny (about 2 per year), so spread+slippage (~0.05 per round trip) is
irrelevant, but the oil swap of −0.01/night long over ~240 nights ≈ 3.4% drag on a ~$70 price each year — that
is the number to beat and the paper ignores it. Our draft adds a catastrophe stop but codes no roll.
**Next step:** test XTIUSD 10y, long Feb-1 to Sep-30, with and without the ATR stop, versus the October–January
short; check whether the post-2008 window flip replicates.
**File:** strategies/xtiusd_seasonal_driving_long/v1.tsf.yaml

## 2 · STRATEGY · WTI session-open momentum vs the prior session close
**Rules:** XTIUSD H1. At each session open (Asian 00:00, London 08:00, US 13:00 UTC) trade the direction of
the move since the same session's close the day before (a fixed 16-hour lookback; close[16] here). Long if the
open is above that reference, short if below. Stop 0.5%, target 0.5%; exit at session end. The source
re-enters the same direction up to 3 times after a stop with targets 0.5/1.0/1.5% — our file codes the first
entry only (the engine has no same-direction scaling re-entry).
**Source:** JuliusScheuerer, "tsmom-backtest" (session-aware TSMOM on Gold/BTC/WTI),
https://github.com/JuliusScheuerer/tsmom-backtest
**Evidence:** WTI minute data 2020-01-02–2024-11-01. Asian session +73.27% (1,826 trades, 49.7% wins, Sharpe
0.68, maxDD 34.9%) and +44.36% (Sharpe 0.48) at their 0.5%/1.0% fee; US session +36.45% (Sharpe 0.42); London
−64.84% (Sharpe −0.78). Third re-entry is negative in every session. Fee is charged on the risk amount, not
the notional (~0.02% of capital per trade at 0.5% fee), and the signal bar's close is used as the fill.
**Critique:** Only the Asian leg works; the modeled fee is far below a real round trip; entry on the signal
close and a fixed 16h lookback approximate the source's "prior session close" (holidays/half-days drift); the
minute data is not in the repo, so the numbers are not independently reproducible.
**Survives costs?** Likely no in real form. A real XTIUSD round trip is ~0.05 ≈ 14% of a 0.5%-stop trade
(~0.35 on ~$70), i.e. about −0.14R per trade; over ~1,800 trades that is roughly $250k against a reported
$73k net — the modeled fee hid it. The Asian leg is the only one worth testing after real costs.
**Next step:** test XTIUSD H1 Asian-session opens only, direction vs the previous session close, charging the
real 0.05 round trip; kill the London/US legs.
**File:** strategies/xtiusd_session_open_momentum/v1.tsf.yaml

## 3 · STRATEGY · WTI moving-average crossover trend, long only
**Rules:** XTIUSD. Enter long when the fast SMA crosses above the slow SMA (daily 20/50); go flat when it
crosses back below. Long only, no stop in the source (our file adds an 8-ATR catastrophe stop). Daily signals
read as D1 context, executed on H4.
**Source:** ryan-deeny, "momentum-backtest" (MA 20/50 on 5y WTI futures, walk-forward),
https://github.com/ryan-deeny/momentum-backtest ; corroborating net-of-cost result: sakshamar20,
"systematic-crude-oil-walkforward", https://github.com/sakshamar20/systematic-crude-oil-walkforward
**Evidence:** ryan-deeny, CL=F 2021–2026 (5y): +12.3% total vs buy & hold +37.8%, Sharpe 0.24, Sortino 0.20,
max drawdown −51.7%, win rate 46.2%, profit factor 1.51, 13 trades, avg hold 43.6 days; two of three
walk-forward periods negative (Sharpe −0.46 and −0.22, then +0.84). No costs modelled. sakshamar20 (2017–2024)
nets 1.5 bps per unit turnover: a fixed moving-average family of (5,20)/(10,50)/(20,100)/(50,200) crossovers
gives Sharpe 0.61, CAGR 6.83%, maxDD −20.9%, but quarterly recent-winner selection does not beat fixed
diversification (Sharpe −0.07); their families run with a 10-observation minimum hold, 15% vol target.
**Critique:** 13 trades over 5 years is a tiny sample; long-only, no stop, fully invested; the +44% period is
one regime; the "moving-average family" is a 4-constituent average, not the single 20/50 pair; no intraday
stops are honestly reproducible from closes. This revisits the failed trend family (Donchian/Turtle,
Supertrend/ADX) with WTI-specific numbers, and the published results are weak-to-null.
**Survives costs?** Costs are not the problem (about 2.6 trades/year). The problem is no edge versus buy &
hold in the long-only, single-pair form; only the diversified fixed family clears costs at Sharpe ~0.6, and
that needs several pairs and a minimum hold the vocabulary cannot express as one file.
**Next step:** test XTIUSD H4, SMA(20/50) on D1 context, long-only and long-short 10y; if long-only fails as
published, test the short side and a (50,200) pair.
**File:** strategies/xtiusd_ma_cross_long/v1.tsf.yaml

## 4 · NOT-TO-TRADE · WTI weekly price direction is not forecastable after leakage is removed
**Rules:** none — evidence of absence. Momentum/carry directional models fail an honest purged,
embargoed walk-forward.
**Source:** NavnoorBawa, "WTI-Crude-Oil-Futures" (purged direction post-mortem and HAR-IV volatility),
https://github.com/NavnoorBawa/WTI-Crude-Oil-Futures
**Evidence:** a weekly direction model reports Sharpe 2.44 (5y) / 2.07 (10y), 66% accuracy, p<0.001 on a
naive split; after a purge + embargo audit it becomes Sharpe −0.66 / −0.11, accuracy 48.2% / 51.6%, p=0.71 /
0.27. Term-structure carry (front vs second contract, purged monthly walk-forward 2004–2024, n=896): 48.1%
accuracy vs a 55.4% base rate (p=1.0), carry-timed Sharpe −0.03 vs buy & hold 0.25. Naive weekly momentum
Sharpe −1.03. The only real skill is a HAR-IV volatility model (72.7% vol-direction accuracy), which needs
options IV (OVX), unavailable here.
**Critique:** A retraction, so it is evidence of absence, not a rule; the 5-day purge may be conservative; the
vol model is genuine but not tradeable on bars alone.
**Survives costs?** N/A — the point is not to trade it.
**Next step:** use this as the prior and the falsification bar: any XTIUSD direction draft must survive a
purge/embargo and beat the 55.4% base rate, not a lucky split.
**File:** none

## 5 · RULE · Naive same-month calendar seasonality does not survive out of sample and is front-run early
**Rules:** as a filter/fact, not a standalone trade: the naive "buy the historically strong month" rule loses
out of sample; the effect, where it exists, is reportedly front-run by one month (e.g. X-11 month minus one).
**Source:** blaquebaux, "bonfire" (honest OOS commodity seasonality),
https://github.com/blaquebaux/bonfire ; Quantpedia, "A Trader's Guide to Front-Running Commodity Seasonality"
https://quantpedia.com/a-traders-guide-to-front-running-commodity-seasonality/
**Evidence:** bonfire, expanding-window, no look-ahead, 2 bps/side: the in-sample best three months look
strong (USO +10.4%) but out of sample USO is −8.3% (Sharpe −0.11) and UNG −18.5%; only corn and DBA stay
weakly positive. Quantpedia sector-ETFs: the naive X-12 signal CAR −4.54% (Sharpe −0.40) while the same
signal shifted one month earlier (X-11) is CAR +6.71% (Sharpe 0.55, maxDD −20.4%).
**Critique:** bonfire trades ETFs so roll/contango bleed may explain part of the OOS loss; Quantpedia's
X-11-minus-one is a second in-sample choice and is cross-sectional commodity-sector ETFs (DBA/DBB/DBE/DBP),
not a single symbol; the overlap with item 1 means the two partly contradict and must be read together.
**Survives costs?** Unknown for a single symbol; the naive version is negative even before costs.
**Next step:** do not trade the plain same-month seasonal; if testing any calendar effect on XTIUSD, test
whether entering one month before the historically strong month beats entering on the month.
**File:** none

## Good places for future searches
- https://github.com/JuliusScheuerer/tsmom-backtest — session TSMOM source code and fee sweep (Gold/BTC/WTI)
- https://github.com/NavnoorBawa/WTI-Crude-Oil-Futures — the purge/embargo audit notebook and vol model
- https://www.jois.eu/files/12_547_Arendas%20et%20al.pdf — full seasonal-return tables for Brent and WTI
- https://quantpedia.com/a-traders-guide-to-front-running-commodity-seasonality/ — front-run seasonality
- TradingView / pinescriptforge CL "Roll Yield Carry" — looked fabricated and term-structure; not opened further

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `xtiusd_seasonal_driving_long` (strategy): Imported: `strategies/xtiusd_seasonal_driving_long/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #2 `xtiusd_session_open_momentum` (strategy): Imported: `strategies/xtiusd_session_open_momentum/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `xtiusd_ma_cross_long` (strategy): Imported: `strategies/xtiusd_ma_cross_long/v1.tsf.yaml`, untested; the Lab tests it by itself
