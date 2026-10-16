# indicator-libraries-open-source-catalogue

Searched: GitHub REST API (repos, trees, raw source files), ta-lib.org/functions. Result: 5 items. Blocked or empty sites: none.

## 1 · RULE · Catalogue of open-source TA indicator libraries (licence, count, formulas, tests)

| repo | licence | indicators | exact published formula? | tests |
|---|---|---|---|---|
| `TA-Lib/ta-lib` (C, the reference) | BSD-3-Clause | 233 funcs (172 indicator + 61 CDL) | **Yes, per function**: `ta-lib.org/functions/<fn>` gives the formula, defaults, accepted ranges and the paper. E.g. CRSI, SWAK_BP. | nightly CI; all native langs generated from one source and diffed vs the C reference |
| `TA-Lib/ta-lib-python` (wrapper) | BSD-2-Clause | = C lib | same | wraps the C tests |
| `TulipCharts/tulipindicators` (C) | LGPL-3.0 | 104 (+23 in `beta/`) | **Partly**: some source files carry the formula/provenance comment (pfe, ce); tulipindicators.org documents the rest; not every fn has an explicit formula | golden vectors in `tests/atoz.txt` (Achelis, hand-corrected) + `candles.txt`; `smoke.c`, `fuzzer.c` |
| `xgboosted/pandas-ta-classic` (Py) | MIT | 224 + 62 native CDL = 284 | **Yes**: every source docstring has Calculation + Sources (the original `twopirllc/pandas-ta` is deleted/404) | best coverage: TA-Lib **live oracle** parity, tulipy **frozen-snapshot** oracle, Hypothesis property tests, lookahead test, degenerate-input test |
| `bukosabino/ta` (Py) | MIT | 43 | **Yes** in docstrings | unit tests + ~30 committed golden CSVs |
| `peerchemist/finta` (Py) | LGPL-3.0 | ~92 | **Yes** in docstrings | `test_unit.py`, `test_reg.py` |
| `nardew/talipp` (Py, streaming/incremental) | MIT | 59 | catalogue links to sources; not a formula per fn | per-indicator test files |
| `mihakralj/QuanTAlib` (C#/Py/Pine) | Apache-2.0 | 447 | validated against TA-Lib/Tulip/Skender/Pandas-TA, then the papers | every fn cross-checked vs ≥3 implementations on GBM data |

Preferred for a trading engine (MIT/BSD/Apache): TA-Lib (BSD-3), pandas-ta-classic (MIT), ta (MIT), talipp (MIT), QuanTAlib (Apache-2.0). tulip (LGPL) and finta (LGPL) are usable but copyleft. TA-Lib + pandas-ta-classic together cover ~all classic functions; both are paste-safe.

## 2 · LEAD · Indicators unique to one library, price-only, with a published use (not in the engine today)

- **PGO (Pretty Good Oscillator)** — pandas-ta-classic only. Mark Johnson. `PGO = (close - SMA(close, n)) / EMA(ATR(high,low,close, n), n)`, n=14. Published rule: long > +3.0, short < -3.0, longer-term breakout. (Draft file below.)
- **QQE** — pandas-ta-classic only. Igor Livshin: smoothed-RSI plus an ATR trailing band; band cross = trend flip. No other library here has it.
- **RSX (Jurik RSX)** — pandas-ta-classic only. Lag-reduced RSI; use as a faster RSI ( >50 / <50 , overbought/oversold).
- **Inertia (Dorsey)** — pandas-ta-classic only. RVI (close-vs-range) smoothed by a linear regression; >50 up-trend, <50 down-trend.
- **RVGI (Relative Vigor Index)** — pandas-ta-classic only. Close-open strength vs high-low range; signal = its 4-bar SMA, crossover trades.
- **SWAK_BP / SWAK_HP / SWAK_2PHP / SWAK_BUTTER / SWAK_GAUSS** — TA-Lib only. John Ehlers' "Swiss Army Knife" filters (TASC Jan 2006); band-pass/notch cycle extractors. Formula published per function.
- **MSW (MESA Sine Wave)** — tulipindicators only. Ehlers: sine + 45°-leading sine; "lead crosses sine" marks a cycle turn. Formula in `indicators/msw.c`.
- **PFE (Polarized Fractal Efficiency)** — tulipindicators only. Robert Colby, *Encyclopedia of Technical Market Indicators* (2002) p.520. EMA-smoothed efficiency of a `n`-bar move; sign = direction, magnitude = efficiency.
- **Ulcer Index** — `ta` only. Martin & McCann drawdown-pain measure; high = stressed, low = calm (useful as a volatility/regime filter).
- **ZigZag / PivotsHL** — talipp only (PivotsHL deprecated). Swing detection at an x% reversal; use to define structure/swings the engine's `structure` does not expose.
- **EBSW (Ehlers Even Better Sinewave)** — pandas-ta-classic only. Ehlers cycle oscillator.
- **Gann HiLo (hilo)** — pandas-ta-classic only; Gann trend-follow line.
- **CRSI (Connors RSI)** and **RVI/RVIR (Relative Volatility Index)** — TA-Lib only. CRSI (Connors 2012) averages RSI(3)+RSI(streak)+percentile-rank; RVI is Dorsey's volatility-direction index.
- Skipped: JMA/HMA/ZLEMA/T3/ALMA/FRAMA/McGinley (only MAs), and any oscillator with no published use.

## 3 · LEAD · Indicators unique to one library, volume/flow-based

- **VZO / PZO (Volume Zone Oscillator)** — finta only. Walid Khalil. `VZO = 100 * EMA(signed volume, n) / EMA(volume, n)`; >+60 overbought / <-60 oversold / ±5 trend bias.
- **TMF (Twiggs Money Flow)** — finta only. Colin Twiggs' Chaikin-like money flow with Wilder smoothing; zero cross = trend.
- **FVE (Finite Volume Elements)** — finta only. Markos Katsanos; a volume-to-range oscillator, sign flips mark momentum.
- **WOBV (Weighted OBV)** — finta only. OBV with a length weighting.
- **ERI (Elder Ray Index / Bull-Bear Power)** — TA-Lib only. `bull = high - EMA(close,n)`, `bear = low - EMA(close,n)`; Elder's Impulse System filter.
- **RVOL (Relative Volume)** — TA-Lib only. Bar volume vs its n-bar average; a broad "is this bar unusual" gate.

## 4 · LEAD · Where the exact formulas and the test oracles are (engineering to reuse, not trade rules)

- **Exact formula per function**: `https://ta-lib.org/functions/` (every fn a page: formula, defaults, accepted range, reference paper). Use it as the canonical formula source when porting any indicator.
- **Golden test vectors**: `TulipCharts/tulipindicators` `tests/atoz.txt` — values from Achelis, *Technical Analysis from A to Z*, hand-corrected where the book rounded; free regression baseline.
- **Oracle parity harness**: `xgboosted/pandas-ta-classic` tests — live TA-Lib oracle for classic fns, a committed `tulipy_oracle.json` snapshot for the rest, plus Hypothesis property tests and a lookahead test. Copy this pattern to validate any new indicator implementation.
- **Cross-implementation validation**: `mihakralj/QuanTAlib` (Apache-2.0) cross-checks all 447 indicators against TA-Lib, Tulip, Skender and Pandas-TA on GBM data; its `lib/filters`, `lib/cycles`, `lib/errors`, `lib/numerics`, `lib/signals` hold calibrated Kalman/Butterworth/Gaussian/Savitzky-Golay filters, Hilbert cycle tools, RMSE/MAE/MAPE/R², and ABOVE/BELOW/ISRISING predicates — the best single source for adding filter/cycle primitives.

## 5 · FORMATION · Pretty Good Oscillator breakout (PGO)

**Rules:** On H4, long when PGO crosses above +3.0, short when it crosses below -3.0. PGO = (close - SMA(close,14)) / EMA(ATR(high,low,close,14),14). Traded as a formation: 1-ATR stop, +1-ATR target (`move_atr`), horizon 50 bars, direction "with". No other filters. Symbols: XAUUSD, NAS100, EURUSD, USDJPY, BTCUSD.
**Source:** Mark Johnson, Pretty Good Oscillator, as documented (Calculation + Sources) in the pandas-ta-classic `pgo.py` docstring, https://github.com/xgboosted/pandas-ta-classic (I read the source, not the original library.tradingtechnologies.com page it cites).
**Evidence:** the source states only the rule ("long if greater than 3.0 and short if less than -3.0", a longer-term breakout system). No data, period, trade count, PF or out-of-sample result is given. Unverified.
**Critique:** the engine has no indicator-of-indicator, so the draft file's denominator is the engine's own `atr` (already Wilder-smoothed true range) instead of the source's `EMA(ATR)` — a one-smoothing approximation, not the exact formula; if that matters, add PGO as a native function. Also: needs H4/D1 bars to reach ±3 (an M15 signal would rarely fire); "longer-term" means the 50-bar horizon may be too short; the ±3 threshold is arbitrary and should be tuned; no volume/liquidity gate.
**Survives costs?** unknown — a slow oscillator, so few trades; on H4 the 1-ATR target is large vs the spread, so costs are unlikely to be the killer, but lower timeframes would.
**Next step:** run the formation on H4 (D1 context) across the five symbols; tune the threshold and the ATR length.
**File:** formations/pgo_breakout.yaml

## Good places for future searches
- https://ta-lib.org/functions/ — one page per function: exact formula, defaults, reference paper (the formula canon).
- https://tulipindicators.org/ — per-indicator pages for the LGPL C library; `beta/` holds extras (ce, pfe, rmta, ikhts).
- https://github.com/xgboosted/pandas-ta-classic — MIT, 284 indicators, docstrings carry Calculation+Sources, oracle/property tests.
- https://github.com/mihakralj/QuanTAlib — Apache-2.0, 447 indicators cross-validated on GBM; filters/cycles/errors/signals categories.
- https://github.com/nardew/talipp — MIT streaming/incremental indicators with a linked catalogue (ZigZag, SFX, SOBV).

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #5 `pgo_breakout` (formation): Imported: `formations/pgo_breakout.yaml`, untested; the Lab tests it by itself
