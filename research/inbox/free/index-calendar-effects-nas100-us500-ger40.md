# index-calendar-effects-nas100-us500-ger40

Searched: web (FOMC cycle/drift, options-expiry/witching-day, turn-of-month, pre-holiday, quad-witching), 2 papers read in full (PDF), several as search snippets. Result: 5 items (1 formation + 1 strategy with draft files, 1 lead, 1 rule, 1 not-to-trade). Blocked or empty sites: sciencedirect.com (app block; abstract only via snippet), quantifiedstrategies.com (reCAPTCHA; snippet only).

Cost basis (costs.md): US500 round trip = 0.5 + 2x0.3 = **1.1 pts** (~1.8 bps at 6,000); the 4x floor is ~7 bps. NAS100 RT = 1 + 2x0.5 = **2 pts** (~1 bp at 20,000). GER40 RT = 1.2 + 2x0.6 = **2.4 pts** (~1 bp at 24,000). Long financing: US500 -1/night, NAS100 -3.5/night, GER40 -3/night (~5-7 bps per 4 nights); short US500 swap is only -0.2/night.

## 1 · FORMATION · Third-Friday options-expiry intraday reversal (the expiry price spike)
**Rules:** US500 / NAS100, M15 (US cash session). On the monthly options-expiry day = the **3rd Friday**, at the US cash open (09:30 ET) the index is at/above the prior close (the expiry spike); it then reverses **down** over the session. Shape claimed: down by ≥0.5 ATR within ~25 M15 bars. The quarterly (quad/triple) witching Fridays (Mar/Jun/Sep/Dec) fall hardest.
**Source:** Baltussen, Terstegge & Whelan (2023), "The Equity Derivative Payoff Bias" (SSRN 4562800), full PDF read. Caporale & Plastun (2021), CESifo WP 9360 "Witching Days and Abnormal Profits", full PDF read.
**Evidence:** 3FPS paper, SPX 2003.2-2021.12: on 3rd Fridays the a.m. settlement (SOQ) exceeds the prior close by **+18.5 bps** (t>4). Quarterly nights: overnight **+27 bps** (t=4.4) then intraday **-37 bps** (t=-3.5); off-quarterly +14 / -6 bps. The full two-leg trade (buy 3rd-Thu close, sell at SOQ, close at Friday close) wins 69%, in 16/19 years, annualised **Sharpe 1.3**, and **24 bps net of costs over 20 h** in E-mini; present in all main US indices incl. NASDAQ 100; p.m.-settled options show *no* pattern. Caporale & Plastun (2000-2021 daily): the witching day (3rd Friday of quarter) is negative for Dow (-0.22% average; 55% of cases), S&P 500 (57%), **Nasdaq (67%)**; exploitable vs random (their test charges no transaction costs).
**Critique:** I code only the intraday short leg; the paper's result also has an overnight long leg (Thu close -> SOQ). The CFD "open" is not the SOQ, and an index CFD trades overnight, so the *overnight spike* is not a single-bar gap for us — hence the formation keys on the 3rd-Friday open, not the gap size. Caporale is a daily close-to-close statistic, no costs. Bps are small and the effect can decay with settlement/venue changes. Single-digit bps per day.
**Survives costs?** Yes, plausibly: a same-day short on US500 pays ~1.8 bps round trip and no swap; the reversal is -6 to -37 bps. NAS100 pays ~1 bp. Both clear the 4x floor. The overnight long leg would pay a swap (~1 pt US500/night) against a 14-27 bps move — thinner but still positive in the paper.
**Next step:** Test US500 + NAS100 M15: short at 09:30 ET on the 3rd Friday, flat at 16:00 ET; split quarterly vs off-quarterly; add GER40 (Eurex expiry is also the 3rd Friday) as an out-of-sample market. Also test the overnight long leg (3rd-Thu US close -> 3rd-Fri US open) separately.
**File:** formations/third_friday_intraday_reversal.yaml

## 2 · STRATEGY · Index turn-of-month long, quarter-end / semi-year months only
**Rules:** US500 / NAS100 / GER40, H1. Long near the close of the last trading day of the month (`trading_days_to_month_end() <= 1`) and hold ~4 trading days into the new month — **only when the month is a quarter-close (Mar, Sep) or, stronger, a semi-year close (Jun, Dec)**. 4-ATR stop (the source has no stop). One trade a month.
**Source:** "Infrequent rebalancing, risk deferral, and equity returns at the turn of the month", J. Int. Financial Markets, Institutions & Money (2026), sciencedirect.com/science/article/abs/pii/S1042443126000259 (search snippet; full text blocked); counter-evidence: Han, Han & Tian (2025), "The disappearing turn-of-month effect", Finance Research Letters (sciencedirect.com/science/article/abs/pii/S1544612324014909).
**Evidence:** New paper: TOM-day mean is +5.2 bps above rest-of-month in ordinary months, but the spread widens by **+7 bps at Mar/Sep quarter-closes and +17 bps at Jun/Dec semi-year closes** (≈12 and 22 bps total); largest after high volatility (+7.8 bps) and recessions (+20 bps); a long-SPX-on-TOM strategy alpha 0.45%/month; effect persists to the end of the sample (US strongest). Counter-evidence: Han/Han/Tian find TOM **disappears entirely after 2001**; SSRN 244085 finds SPX-futures TOM gone after 1990.
**Critique:** Directly conflicted literature. The Lab already failed all-month TOM: `nas100_turn_of_month` (and wide copy) excess +0.07 R, +0.03R after costs, interval spanning 0. The risk-state conditioning needs VIX (excluded data), so only the quarter/semi-year calendar gate is testable here. The 2026 paper is not peer-confirmed in our hands (sciencedirect blocked).
**Survives costs?** Marginal: US500 RT ~1.8 bps and a 4-night hold adds ~6.7 bps long swap; the semi-year +22 bps still nets positive, the quarter +12 bps is close. GER40/NAS100 pay ~1 bp RT but ~5-7 bps of 4-night swap. It only earns a test because the proposed edge is the quarter/semi-year subset, not the dead all-month version.
**Next step:** Test 2016+ US500 / NAS100 / GER40 H1, long last-trading-day close, exit after ~4 trading days, comparing **all months vs Jun+Dec only vs Mar+Sep only**; report net per event after swap, and the 2016-2020 vs 2021-2026 split.
**File:** strategies/index_tom_quarter_end/v1.tsf.yaml

## 3 · LEAD · The FOMC cycle (even weeks), not the dead pre-FOMC drift
**Rules:** US500 / NAS100, daily. Hold long during **even weeks in FOMC-cycle time** — week 0 (days -1 to +3 from the announcement), week 2 (days 9-13), week 4 (19-23), week 6 (29-33); stay out (or short) in odd weeks. Timed off the *scheduled FOMC meeting dates*.
**Source:** Cieslak, Morse & Vissing-Jorgensen (2019), "Stock Returns over the FOMC Cycle", Journal of Finance 74(5), 2201-2248 (search snippet); Kurov, Wolfe & Gilbert (2021), "The disappearing pre-FOMC announcement drift", Finance Research Letters 40.
**Evidence:** 1994-2016 (184 meetings): the *entire* US equity premium is earned in even FOMC-cycle weeks. Week 0 avg excess +0.57%, week 2 +0.30%, week 4 +0.42%, week 6 +0.61%; odd weeks ≈ 0 or negative. Strategy "long even weeks only": Sharpe **0.92 vs 0.45** buy-and-hold, $1 -> $15.22 vs $7.68 over 1994-2016; present in non-US markets too. Separately, the *pre-announcement* drift (Lucca-Moench) is confirmed **dead after 2015** (Kurov et al.: mean pre-FOMC return 0.445% in Apr2011-Dec2015 -> 0.092% in Jan2016-Dec2019, Wilcoxon p<1%), explaining why the Lab's `pre-FOMC drift` failed.
**Critique:** Needs an external FOMC meeting calendar — **not expressible in our vocabulary** (no "days to/from FOMC" function), so no draft file. The cycle result is in-sample 1994-2016 and is a well-known published anomaly (publication-decay risk); it also requires holding overnight/weekly (swap).
**Survives costs?** Untestable as written until an FOMC date list is available; as a low-turnover daily long (~half the days) on an index CFD the financing cost is the main drag and must be netted.
**Next step:** If TradeLab adds an FOMC-date calendar, test "long US500/NAS100 in even FOMC-cycle weeks (days -1..+3, 9..13, 19..23, 29..33), flat otherwise", 2016+, net of swap; compare against odd weeks and against buy-and-hold.
**File:** none (needs an FOMC-date capability the engine lacks)

## 4 · NOT-TO-TRADE · The pre-holiday effect on large-cap indices
**Rules:** Do not trade "long the index on the day before a market holiday" as a standalone calendar edge on US500 / NAS100 / GER40.
**Source:** Ko (2021), "The Pre-Holiday Premium of Ariel (1990) Has Largely Become A Small-Firm Effect Out of Sample" (cfr.ivo-welch.org); Robins & Smith (2018, SSRN 3298365); Albertson et al. (2026), Review of Financial Economics (search snippets).
**Evidence:** Ko: the pre-holiday premium for CRSP value-weight / large-cap indices (S&P 500, DJIA) is **insignificant 1983-2019** and "completely vanished after 1990" once weekend/turn-of-year effects are controlled; it survives only in small firms. Robins & Smith confirm the effect is sample-dependent with no consistent subperiod result (though still significant in the VW portfolio). Albertson et al. (2014-2024, NYSE/S&P 500) find positive *abnormal* returns only for a few specific holidays (MLK, Presidents' Day, Thanksgiving) using a market model, not a costed trade.
**Critique:** The Lab's own `pre_holiday_friday_up` already failed (+0.14 R excess but -0.06R as a trade on 160 events), consistent with Ko. The 2026 positive result is holiday-specific, abnormal-return based, and small-sample (~10 years of ~3-6 holidays).
**Survives costs?** No, not as a broad pre-holiday long. Any remaining effect is large-holiday-specific and must clear US500's ~1.8 bps RT plus an overnight swap; the evidence does not support it.
**Next step:** Do not re-test the broad pre-holiday long. If desired, test only the day-before-Thanksgiving and day-before-Christmas windows, long US500, exit same day close.
**File:** none (not-to-trade)

## 5 · RULE · Options-expiry WEEK drifts up; the week AFTER it drifts down (Jun/Sep worst)
**Rules (usable as a calendar filter, not a full entry/stop/exit set):**
- The **options-expiration week** (the Mon-Fri week containing the 3rd Friday) has above-average index returns: favour longs inside it.
- The **week after** options expiration has below-average returns: avoid longs / favour the short side, concentrated in **June and September**.
**Source:** Stivers & Sun (2013), "Returns and option activity over the option-expiration week for S&P 100 stocks", J. Banking & Finance 37, 4226-4240 (search snippet); QuantConnect strategy library "Option Expiration Week Effect" (Jing Wu, 2024); QuantifiedStrategies quadruple-witching / OE-week articles (snippet; site reCAPTCHA-blocked).
**Evidence:** Stivers & Sun, 1996-2008: S&P 100 option-active large caps average **0.45% in OE weeks vs 0.12% in other weeks** (Sharpe 0.57 vs 0.07); 4th-Friday week underperforms (-0.03%); for the S&P 500 index the OE-week return is high 1983-2008 but *not* pre-1983. QuantConnect implements it as long S&P 100 from the start of the OE week. QuantifiedStrategies (snippets): SPY OE week +0.2%/week (CAGR 2%, 0.03% costs assumed), QQQ +0.25%/trade; the week after OE -0.3% (42% win), Jun/Sep worst.
**Critique:** Stivers-Sun is a stock-level cross-sectional effect (option-active names), not an index-timing signal; the index version is weaker and pre-1983 absent. QuantifiedStrategies numbers are unverified marketing (site blocked). A Lab strategy `opex_week_long` already exists — this is the *week-after short* angle, which is new.
**Survives costs?** Plausible for the week-after short (US500 ~1.1 pts RT, plus only -0.2/night short swap; a ~-0.3% weak week clears it), but the OE-week long overlaps the existing `opex_week_long`.
**Next step:** Test a US500/NAS100 short over the 5 sessions after the 3rd Friday (flat before weekend where possible), split Jun+Sep vs the rest; do not add another OE-week long (already have `opex_week_long`).
**File:** none (filter + already-covered long; the week-after short is a rule to fold into a future draft)

## Good places for future searches
- https://optionshawk.com/wp-content/uploads/SSRN-id4562800-3fe0801fceb4011e.pdf : the "Equity Derivative Payoff Bias" / 3FPS paper — exact bps, quarterly/off-quarterly split, costed net (read in full).
- https://www.ifo.de/DocDL/cesifo1_wp9360.pdf : Caporale & Plastun witching-day event study, Dow/SP500/Nasdaq 2000-2021 (read in full).
- https://www.quantconnect.com/research/15295/option-expiration-week-effect/ : runnable OE-week implementation, references Stivers-Sun (snippet).
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7525326/ : "The disappearing pre-FOMC announcement drift" — the post-2015 null (snippet).
- https://faculty.haas.berkeley.edu/morse/research/papers/cycle_paper_cieslak_morse_vissingjorgensen.pdf : FOMC-cycle paper (PDF link found; would need an FOMC calendar to test).
- https://cfr.ivo-welch.org/published-old/papers/ko2021pre.pdf : pre-holiday effect out-of-sample (snippet).
- sciencedirect.com and quantifiedstrategies.com : both blocked (app block / reCAPTCHA) — snippets only.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `third_friday_intraday_reversal` (formation): Imported: `formations/third_friday_intraday_reversal.yaml`, untested; the Lab tests it by itself
- item #2 `index_tom_quarter_end` (strategy): Imported: `strategies/index_tom_quarter_end/v1.tsf.yaml`, untested; the Lab tests it by itself
