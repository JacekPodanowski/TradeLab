# general-economic-laws
Searched: academic PDFs (arXiv, journal mirrors, central-bank/BIS/Wharton servers) for proven market laws.
Result: 12 items (1–4 pre-existing, 5–12 new). Blocked: SSRN, ScienceDirect (abstracts only).
**For `compendium.md`:** background laws; the Manager decides what becomes a filter, gate or context rule.

## 1 · NOT-TO-TRADE · Five acceptance gates: most intraday OHLCV signals die before trading
**Rules:** pass only if ALL hold on expanding-window walk-forward OOS: (1) T ≥ 2.0 on OOS **net**; (2) ≥ 30 trades/fold; (3) positive net after round-trip friction; (4) same sign all three OOS years; (5) permutation p < 0.05. MNQ round trip ≈ 2.0 pts ($4).
**Source:** Mesfin, arXiv 2605.04004 (2026), https://arxiv.org/pdf/2605.04004 (17 pp, read in full)
**Evidence:** 947 days M5 2021–2025, 14 signal families (ORB, gap fills, volume spikes, session momentum): **zero** passed all five; 11 died because gross 0.07–1.50 pts < 2.0-pt friction floor. Positive controls passed (OOS T = 3.11, 4.30) → battery detects real edge.
**Critique:** single author, unreplicated; single-M5-bar prediction is the weakest edge class.
**Survives costs?** It *is* the cost lesson: gross < friction = kill test #1 (same as costs.md).
**Next step:** adopt the five gates as the compendium's acceptance battery.

## 2 · RULE · Sign of the past 12 months predicts the next month (time-series momentum)
**Rules:** direction = sign of own past-12-month excess return; hold 1 month; size ∝ 1/ex-ante vol.
**Source:** Moskowitz, Ooi & Pedersen, JFE 104(2) 2012, https://w4.stern.nyu.edu/facdir/lpederse/papers/TimeSeriesMomentum.pdf (read in full)
**Evidence:** 58 liquid futures 1965–2009: **all 58 positive**, 52 significant at 5%; pooled gross Sharpe ≈ 1.1; continuation 1–12 months, partial reversal ~4 years; profits concentrated in extreme markets.
**Critique:** headline tables gross; monthly horizon vs our M1–H4 book; related short-horizon trend dead in failed.md (donchian, supertrend) — revisit only with the horizon argument.
**Survives costs?** As monthly futures trades plausibly; take the *law* (own-history sign carries information).
**Next step:** D1 sign-of-past-12m gate on NAS100/gold trend entries — explicitly a failed-family revisit.

## 3 · RULE · Eleven stylized facts of asset returns (the risk laws everything assumes)
**Facts (Cont):** 1) no linear autocorrelation except < ~20 min; 2) heavy tails, tail index 2–5, 5-min kurtosis ≈ 74 (USD/DM) vs ≈ 16 (S&P); 3) drawdowns > up-moves in equities; 4) more Gaussian at longer horizons; 5) vol in irregular bursts; 6) **volatility clusters**; 7) tails stay heavy after vol-adjusting; 8) absolute-return autocorrelation decays as a power law (0.2–0.4); 9) **leverage effect** — falls raise subsequent vol, not the reverse; 10) volume tracks vol; 11) coarse-scale vol predicts fine-scale vol.
**Source:** Cont, "Empirical properties of asset returns", Quantitative Finance 1 (2001) 223–236, https://finance.martinsewell.com/stylized-facts/distribution/Cont2001.pdf (14 pp, read in full)
**Evidence:** synthesis of decades across stocks, FX, futures; 2024 replication confirms 8/11 on Dow-30 intraday.
**Critique:** qualitative laws, not signals; a few weaken at modern tick frequency.
**Survives costs?** N/A — why Gaussian CIs, Sharpe-on-returns and static stops mislead. Boundary: K-algo-007 already killed *cutting exposure after vol spikes as direction*.
**Next step:** fat tails → judge by trade counts + permutation gates; leverage effect → expect vol to rise after down-moves.

## 4 · RULE · Currencies appreciate when equities fall (risk-off co-movement)
**Rules:** on risk-off days (S&P down, US bonds up, FX vol up) CHF, then JPY/EUR appreciate vs USD; GBP weakest haven; USD itself pro-cyclical with equities. Strongest at 1–2 day frequency.
**Source:** Ranaldo & Söderlind, "Safe Haven Currencies", SNB WP 2007-17, https://www.snb.ch/public/asset/en/www-snb-ch/publications/research/working-papers/2007/working_paper_2007_17/publications0_en/working_paper_2007_17.n.pdf (read in full)
**Evidence:** 1993–2006 high-frequency: on worst 2% of days (~60), the equity drop alone predicts ≥ 0.34% CHF appreciation; FX-vol channel ≥ 1%; holds on cross-rates, in calm and crisis alike.
**Critique:** pre-2007, no gold; JPY haven status weakened post-Abenomics/2022 (IMF WP/13/228, excerpt only); conditional correlation, not a per-event guarantee.
**Survives costs?** Testable on our book (daily horizon → few trades, cost trivial).
**Next step:** NAS100 D1 ≤ −1σ → sign of USDJPY/EURUSD/GBPUSD/XAUUSD next 1–2 days, split pre/post-2010.

## 5 · RULE · Sell in May: the winter half-year beats the summer half-year, worldwide
**Rules:** hold risk assets Nov–Apr, stand aside (or halve) May–Oct; month filter only, no price condition; use as D1 direction/veto filter, not a standalone trade.
**Source:** Jacobsen & Zhang, https://www.bnains.org/backtest/periode/The_Halloween_Indicator_everywhere_and_all_the_time_-_Ben_Jacobsen_%26_Cherry_Y._Zhang.pdf (read in full); original Bouman & Jacobsen AER 92(5) 2002
**Evidence:** 55,425 monthly obs, 108 markets, 319 years: winter +4.52%/6mo vs summer (t = 9.69); higher in 81/108 countries, significant in 35 vs 2 the other way; last 50 years gap 5–8.3%/6mo and *stronger*; UK 5-year horizon: Halloween beats buy-and-hold 80% of time; not explained by risk (second moment).
**Critique:** monthly horizon — a *filter*, not a trade; US effect weaker than Europe's; risk-aversion explanations exist (Keloharju 2016).
**Survives costs?** As a veto filter it costs nothing; pay-off is avoided negative drift.
**Next step:** season gate on NAS100/US500/GER40: long-only May–Oct vs Nov–Apr on 10y D1 after costs?

## 6 · RULE · The trading day before a holiday rises (pre-holiday effect)
**Rules:** on the last trading day before a market holiday, index returns are large and positive and vol is *lower*; gains accrue all day. Calendar condition only.
**Source:** Ariel, "High Stock Returns before Holidays", J. Finance 45(5) 1990, https://repec.udesa.edu.ar/pub/Finanzas/Journals/Journal%20of%20Finance/45/5/2328753.pdf (read in full); Andersen, JF Research 2009 (abstract read, https://onlinelibrary.wiley.com/doi/10.1111/j.1475-6803.2009.01260.x)
**Evidence:** CRSP 1963–1982: pre-holiday mean **9–14× ordinary daily mean**; the 8 pre-holiday days (3.19% of days) earned **>1/3 of the market's total 20-year return**; survives January/weekend controls (t = 5.97/4.93); replicated NYSE/AMEX/NASDAQ, UK, Japan (Kim & Park 2009), Taiwan 1971–2011 (Liu 2013); Andersen: ~3× mean, *lower* conditional vol, robust to costs.
**Critique:** equity evidence; FX trades near-continuously (only index/oil/gold have real closings); ~8 events/year → needs the full 10y to test.
**Survives costs?** One-day holds: swap ≈ 0, plausible on CFDs if the effect size survives.
**Next step:** NAS100/US500/GER40/XTIUSD: D1 long on pre-holiday bar, exit next open; raw vs placebo days.

## 7 · RULE · Scheduled macro-announcement days carry most of the equity risk premium
**Rules:** on CPI/PPI/employment/FOMC days index excess returns are ~10× ordinary days while realized vol is only ~4–10% higher — reward is for *macro state risk*, not variance; non-announcement premium ≈ 0. Use as a long-bias gate on index days, not a "buy the release" signal.
**Source:** Savor & Wilson, "How Much Do Investors Care About Macroeconomic Risk?", JFQA 48(2) 2013, https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/1018.pdf (read in full); follow-up "A tale of two days", JFE 113(2) 2014 (abstract read)
**Evidence:** US 1958–2009: **11.4 bps mean excess on announcement days vs 1.1 bps other days** (t = 3.77); non-announcement mean indistinguishable from zero → **>60% of the annual ERP on 13% of days**; Sharpe ~10×; dispersion only 4–10% higher; T-bill return 0.2 bps *lower* (precautionary saving); differential widens +60% when market variance doubles.
**Critique:** daily US equity premium, pre-2010; sign of a *single* announcement day is still noise — closest failed line nfp_first15_continuation (direction after release) is a different claim.
**Survives costs?** N/A as a law; as a gate it only trades more selectively.
**Next step:** NAS100/US500 D1: scheduled-US-release days vs rest on 10y; does a long-bias filter help?

## 8 · STRATEGY · Cross-sectional currency momentum (long winners, short losers, 1 month)
**Rules:** monthly, rank currencies by past 1-month excess return vs USD; long top tercile, short bottom, hold 1 month — basket spread, not carry, not single-pair time-series.
**Source:** Menkhoff, Sarno, Schmeling & Schrimpf, "Currency momentum strategies", JFE 106(3) 2012, https://www.bis.org/publications/working-paper-366-currency-momentum-strategies.pdf (read in full)
**Evidence:** Jan 1976–Jan 2010, up to 48 currencies: spread **up to 10% p.a. gross**, ~4% net of full bid–ask; not explained by risk factors, carry, vol or MA-crossover rules; continuation then reversal to 36 months; persists in- and out-of-sample.
**Critique:** our FX book is 6 USD majors — edge is ~8% in high-vol currencies vs ~4% in majors; profitability varies over time; monthly horizon; basket leg needs engine support.
**Survives costs?** Majors have the tightest spreads in costs.md; 12 trades/year → swap matters on JPY/AUD.
**Next step:** D1 1-month returns of 5 USD pairs — does top-minus-bottom quintile predict next month on 10y?

## 9 · RULE · Close substitutes converge (relative-value / pairs law)
**Rules:** two assets with highly correlated normalized prices diverge → short rich, long cheap → spread reverts; match on minimum distance of normalized price history; trade only beyond a spread threshold.
**Source:** Gatev, Goetzmann & Rouwenhorst, RFS 19(3) 2006, http://stat.wharton.upenn.edu/~steele/Courses/434/434Context/PairsTrading/PairsTradingGGR.pdf (read in full)
**Evidence:** US stocks daily 1962–2002: top-pairs portfolios **up to 11% annualized excess**, above conservative costs; 20-pairs portfolio negative in only 71/474 months; survives a 4-year true OOS test; bootstrap rules out plain mean reversion; profits tied to enforcing the law of one price.
**Critique:** equity pairs, 1962–2002 golden era — documented decay after 2005 (Jacobs & Weber, not read); needs long+short on both legs; our correlated sets (US500/GER40/NAS100, XAU/XAG, EUR/GBP, BTC/ETH) also co-move on common shocks — a "divergence" can be real.
**Survives costs?** Double spread+slippage → only works with a wide threshold (gold-pro-scalper cost gate); as a *law* it also warns: never assume fast convergence.
**Next step:** spread z-score US500 vs GER40, XAUUSD vs XAGUSD on D1: does |z| > 2 converge in ~20 bars over 10y?

## 10 · RULE · Correlation between markets rises in bear markets, not in bull markets
**Rules:** diversification across equity markets fails on the downside; correlation follows the *market trend*, not volatility itself; don't size two "diversified" index positions as independent in a downtrend; hedges (bond/CHF/JPY legs) work best when stocks fall.
**Source:** Longin & Solnik, "Extreme Correlation of International Equity Markets", J. Finance 56(2) 2001, https://www.longin.fr/Recherche_Publications/Articles_pdf/Longin_Solnik_Extreme_corelation_of_international_equity_market.pdf (read in full)
**Evidence:** MSCI monthly, 5 largest markets, 1959–1996 (456 obs), extreme-value-tail method: multivariate normality rejected for the **negative** tail only; conditional correlation rises in bears, falls in bulls; time-varying-vol GARCH with constant correlation cannot reproduce it.
**Critique:** monthly equity indexes, pre-1997; tail correlation ≠ Pearson — re-measure on our symbols.
**Survives costs?** N/A — risk law: sets position limits (never NAS100 + US500 as two bets in a downtrend), justifies risk-off hedges as a *regime* tool, complements item 4.
**Next step:** rolling 20-day correlation NAS100–US500 and XAUUSD–EURUSD split by trend sign on 10y → portfolio-level gate, not a trade.

## 11 · NOT-TO-TRADE · Almost every day trader loses once costs are counted (overconfidence, measured)
**Rules:** none — the law: aggressive high-frequency trading has negative expected net return for ~80–97% of participants; only a stable <1% minority shows repeatable skill → every idea must clear costs *after* costs, and turnover itself is the main killer.
**Source:** Barber, Lee, Liu & Odean, "Do Individual Day Traders Make Money? Evidence from Taiwan", https://faculty.haas.berkeley.edu/odean/papers/Day%20Traders/Day%20Trade%20040330.pdf (read in full); Barber et al., "Learning, fast or slow", Rev. Asset Studies 10(1) 2020 (abstract read)
**Evidence:** Taiwan 1995–1999 complete tape (day trading = 20%+ of volume): heavy day traders earn **gross** NT 36.4 m/day but lose **NT 68.9 m/day after costs**; **>8 of 10 lose per typical half-year**, 19% net-profit at a low 7 bp commission; ~1% earn persistently (top cohort's picks beat by 62 bps/day); 1992–2006 follow-up: aggregate −7 bps gross/day, −23.9 bps net; 74% of volume from traders with loss histories; 97% likely future losers.
**Critique:** Taiwan stocks, not FX/CFD; the persistent-skill tail shows skill *can* cover costs — law is about the cross-section of traders, not a proof no strategy works.
**Survives costs?** It *is* the cost argument: costs.md's 4× round-trip floor and item 1's friction gate are the strategy-level version.
**Next step:** compendium background; hard kill-tests on turnover-heavy systems (high-frequency edges in failed.md all died exactly this way).

## 12 · FORMATION · Gold has a season: autumn/winter strong, mid-year weak (but the months move)
**Rules (claim):** XAUUSD D1 positive and significant in **September and November** (Baur's "autumn effect"), highest vol of the year in autumn; later replication finds the effect *rotated* to a **winter effect** (Dec–Feb up, Jun–Jul down). Tradeable form: month-of-year filter on long gold exposure.
**Source:** Baur, "The autumn effect of gold", Research in International Business and Finance 27 (2013), https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1989593 (abstract read; ScienceDirect blocked); replication Potrykus & Augustynowicz, IJOMAE 60(3) 2024 (abstract read, https://ideas.repec.org/a/vrs/ijomae/v60y2024i3p157-172n1001.html); supporting Gülseven, arXiv 2003.11027 (https://arxiv.org/pdf/2003.11027.pdf)
**Evidence:** Baur: London spot + COMEX 1981–2010 (7,802 obs): only Sept (+2.2%/mo) and Nov (+1.8%) significant, robust to stock indices, VIX, rates, trade-weighted USD and GARCH controls; no pattern in silver. Gülseven: 1970–2015 in 12 currencies — Nov/Jan/Feb positive, Jun/Jul negative (July ~2% below average). 2024 replication: autumn effect **reversed** to winter — consistent with adaptive markets.
**Critique:** month effects are the most mined family; the *rotation* is the real finding — a fixed month rule will decay (same failure mode as all calendar anomalies); failed day-of-week gold lines nearby.
**Survives costs?** As a month *filter* costs nothing; test as veto: long-only XAUUSD strong months vs rest, 10y D1, accept only if month ranking stable across 5y/10y halves.
**Next step:** all 12 months' means + month-pair permutation placebo; control symbol XAGUSD.

## Good places for future searches
- `https://www.bnains.org/backtest/periode/` — Jacobsen's full-text Sell-in-May PDF archive (plain fetch)
- `https://repec.udesa.edu.ar/pub/Finanzas/Journals/` — journal PDF mirrors (Ariel, Gatev, Longin read here)
- `https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/` — Wharton WPs (Savor & Wilson)
- `https://www.bis.org/publications/working-paper-*` — BIS WPs, plain PDFs (FX/momentum literature)
- `https://finance.martinsewell.com/` — curated stylized-facts/anomaly PDF mirror
- `https://faculty.haas.berkeley.edu/odean/papers/` — Odean behavioural-finance PDFs (trader-loss papers)
- `https://ideas.repec.org/` — RePEc abstracts: check numbers fast when the PDF is paywalled
- Crypto calendar seasonality: NOT robust — Caporale & Plastun Monday effect (Brunel full text
  `https://bura.brunel.ac.uk/bitstream/2438/17208/3/FullText.pdf`) dies after 2015 per "Revisiting
  seasonality in cryptocurrencies" (2024, abstract read) — skip without new evidence

## TradeLab import

No draft: the converter found nothing codable in it. Review its items as usual.
