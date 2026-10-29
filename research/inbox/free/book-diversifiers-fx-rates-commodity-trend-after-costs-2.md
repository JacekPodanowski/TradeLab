# book-diversifiers-fx-rates-commodity-trend-after-costs-2
Searched: YuRa Trading blog (BTC/EURJPY/gold Donchian case files), puneet-sharma-fx/g10-systematic-fx strategies #25/#28 + STRATEGIES.md, AaroNLaU0307/quant-trend-research (XAUUSD Donchian HTF), quantpedia commodity-seasonality, github FX trend repos. Result: 3 formations + 2 not-to-trade. Blocked or empty sites: quantifiedstrategies.com (reCAPTCHA wall), SSRN (origin block), ScienceDirect (app block); GitHub search API 403 (used raw repo reads).

## 1 · FORMATION · BTCUSD H4 Donchian trend (10-bar close breakout, 55-bar midline filter)
**Rules:** detect long when the last finished close is the highest close of the past 10 bars and above the 55-bar Donchian midline; short is the mirror (lowest close of past 10 bars below the midline). Exit on the opposite 15-bar channel; disaster stop 1.5 x 20-bar ATR; one position; H4; BTCUSD.
**Source:** YuRa Trading, "A Bitcoin Trend System Made $5,380 on Unseen Years", https://yuratrading.com/blogs/btc-donchian-trend (results: https://yuratrading.com/results/btc-donchian-trend)
**Evidence:** 7y Dukascopy tick data repriced at IC Markets costs ($5 spread, $3.50/side/lot commission, 20%/yr long financing). IS 2019-2021: 258 trades, PF 1.533. OOS 2022-2025 (single run): +$5,380.47 on $10,000, 425 trades, PF 1.173, win rate 25.4%, max DD 14.66%, ~11.4%/yr, $2,130.25 financing paid. 77% of IS PF retained (>70% gate); survives $25 spread stress ($3,986.47) and +$5/side commission ($4,683.47); beats 12-month momentum (0.777 vs 0.636 return/DD). Longs make $6,976.69, shorts lose $1,596.22. Monte Carlo: 19.45% of 10,000 resamples end in loss.
**Critique:** Single OOS run; 2 of 4 OOS years negative (2022 -3.8%, 2025 -9.8%); failed 3 of 14 quality gates (PF 1.173 below bar, ~30% realistic drawdown); midline filter is the part that may not transfer (see item 5).
**Survives costs?** Yes but marginal: PF 1.17 after full retail costs incl. 20%/yr financing; the spread is the binding constraint (vendor spread loses, broker spread wins).
**Next step:** TradeLab test on BTCUSD H4; check long-only variant (shorts are the drag) and whether the midline filter survives on our data.
**File:** formations/btc_donchian_trend.yaml

## 2 · FORMATION · EURJPY H4 Donchian channel breakout (carry-cross trend)
**Rules:** buy on a close above the N-bar (default 20) Donchian channel high; sell on a close below the N-bar channel low; exit on the opposite channel break; ATR disaster stop; H4; EURJPY. Channel length tested 10-40.
**Source:** YuRa Trading, "We Gave a Trend System Five Years of Sample...", https://yuratrading.com/blogs/eurjpy-donchian-trend
**Evidence:** 5y in-sample 2017-2022 (slow-trend window), native asymmetric swap included. 14 of 27 settings profitable; best +$4,993 over 688 trades, PF 1.17 (gate 1.3). Adding a 50-bar midline filter cut profitable settings 14 -> 10, best PF 1.17 -> 1.10, best result $4,993 -> $909.
**Critique:** PF 1.17 never reaches the 1.3 gate; ~280-690 trades per setting so this is a quality issue not sample size. Trend filter removes crash winners on a carry cross.
**Survives costs?** Borderline: PF 1.17 after swap; above 1.0 but below our 1.3 gate and the 4x round-trip rule of thumb.
**Next step:** TradeLab test on EURJPY H4; try long-only (carry cross crashes are short-side winners) and report per-year stability.
**File:** formations/eurjpy_donchian_breakout.yaml

## 3 · FORMATION · Commodity H4 Turtle-style 20-day breakout (silver, oil, gas)
**Rules:** entry on a close beyond the 20-day (120 H4-bar) channel high/low; exit on the opposite 10-day (60 H4-bar) channel break; hard stop 2N; H4; XAGUSD, XTIUSD, XNGUSD. (Translated from daily to H4 bars.)
**Source:** puneet-sharma-fx/g10-systematic-fx, strategy #25 (Turtle System 1 on commodities + crypto) and #28 (20/50 MA crossover), https://github.com/puneet-sharma-fx/g10-systematic-fx (STRATEGIES.md)
**Evidence:** #25 2010-2024, 8 instruments (gold, silver, copper, oil, gas, soy, BTC, ETH), net Sharpe +0.43, PF 1.36, daily skew +0.82, 1217 trades, 10 bps RT, inverse-vol sizing (5% per instrument, cap 30%). #28 same universe MA crossover +0.42 / PF 1.47. Same spec on G10 FX is negative (Turtle -0.28, MA -0.09). Per-instrument: silver PF +0.83 (Turtle) vs +0.16 (MA); gold -0.28 (Turtle) vs -0.31 (MA) on some specs.
**Critique:** Portfolio-level result (inverse-vol across 8 instruments); single-symbol TradeLab test will differ. Daily rules translated to H4 (120-bar channel) changes frequency. Gold is the weak leg.
**Survives costs?** Yes: PF 1.36-1.47 after 10 bps RT on the portfolio; single-symbol results vary (silver strong, gold weak).
**Next step:** TradeLab test on XAGUSD, XTIUSD, XNGUSD H4 separately; long-only variant; check correlation to gold/Nasdaq.
**File:** formations/commodity_trend_breakout.yaml

## 4 · NOT-TO-TRADE · Gold chandelier breakout (Donchian-20 + EMA filter + 4x ATR chandelier)
**Rules:** buy on a close above the 20-day high when an EMA trend filter points up; exit on a chandelier trailing stop at highest high - 4 x ATR; XAUUSD daily. (Exact EMA length paywalled; YuRa tested several.)
**Source:** YuRa Trading, "A Gold System With 28 Years of Published Results Met Our Tester", https://yuratrading.com/blogs/gold-chandelier-breakout
**Evidence:** Published claim PF 1.85 over 28y (104 trades, 40.38% win, costs included). YuRa H4 grid (channels 10-40, 36 settings) 2019-2022: 16/36 profitable, best +$742 on $10,000 over 104 trades, PF 1.14 (gate 1.30 and 150 trades). EMA filter changed nothing at any length; slower channels always better; at 40 H4 bars only ~100 trades in 3y.
**Critique:** Edge (if any) lives at daily speed (~4 trades/yr), untestable on one market; YuRa's 2019-2022 window includes the sideways regime that pays for the trend.
**Survives costs?** No: best PF 1.14 below the 1.30 gate; 0 of 36 settings pass.
**Next step:** Do not draft; if re-tested, use a 5y in-sample window (2017-2022) and treat as a portfolio leg only.

## 5 · NOT-TO-TRADE · XAUUSD objective Donchian-20 breakout with HTF EMA55/144 filter
**Rules:** HTF (daily) Vegas tunnel - long-only above both EMA55 and EMA144, short-only below both; entry on an H4/H1 close beyond the prior 20-bar Donchian high/low; initial stop 2 x ATR; exit trailing the latest confirmed swing (trail_only). XAUUSD.
**Source:** AaroNLaU0307/quant-trend-research, https://github.com/AaroNLaU0307/quant-trend-research (README + bias audit)
**Evidence:** XAUUSD 2015-2023, costs modelled (half-spread, slippage, commission, swap, gap-aware fills). H4 pooled (n=242): +0.102R, 95% CI [-0.092, +0.329] (crosses 0), PF 1.21, 37% win. H1 pooled (n=743): -0.004R, CI [-0.112, +0.108]. ADX(14) filter (threshold 25, not tuned) cut trades ~42% with no expectancy gain; all CIs cross 0. Monte Carlo: H1 ~48-58% chance of loss, ~46-58% chance of >=20% drawdown. Drop the single best trade and H4 E[R] falls to ~+0.05R.
**Critique:** Tail-driven not edge-driven; single-instrument trend alpha is thin (matches YuRa's conclusion). A 50-bar midline trend filter on EURJPY also hurt (PF 1.17 -> 1.10) by removing crash winners - trend filters on breakout systems often delete the very trades that pay.
**Survives costs?** No: expectancy CI crosses 0 in every stratum after full costs.
**Next step:** Do not draft as a standalone; use only as a diversifying leg in a multi-asset trend portfolio, judged by forward testing not backtests.

## Good places for future searches
- https://yuratrading.com/blogs - honest cost-included case files (Donchian on BTC/EURJPY/gold, ICT Silver Bullet, etc.); exact rules in "Backtest Files"; 14 quality gates; good for NOT-TO-TRADE leads.
- https://github.com/puneet-sharma-fx/g10-systematic-fx - STRATEGIES.md audit trail; #25/#28 commodity trend rules with per-instrument PFs; FX rate-diff family is confirmed look-ahead (do not reuse).
- https://github.com/AaroNLaU0307/quant-trend-research - no-look-ahead engine + Monte Carlo + ADX controlled experiment; good methodology source, negative result on XAUUSD.
- https://www.tradingstats.net/ - per-case compiled intraday stats (gap fill, ORB, price extension); costs not modelled; verify before use.
EOF
wc -l /work/results/book-diversifiers-fx-rates-commodity-trend-after-costs-2.md

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #1 `btc_donchian_trend` (formation): Imported: `formations/btc_donchian_trend.yaml`, untested; the Lab tests it by itself
- item #2 `eurjpy_donchian_breakout` (formation): Imported: `formations/eurjpy_donchian_breakout.yaml`, untested; the Lab tests it by itself
- item #3 `commodity_trend_breakout` (formation): Imported: `formations/commodity_trend_breakout.yaml`, untested; the Lab tests it by itself
