# IDEAS: improving TradeLab

The Manager (TradeLab's AI) writes ideas here for making TradeLab better: automating work it keeps doing by hand, better data for analysis, saving tokens, fixing oddities, new strategies and research. The results of its nightly **tools audit** ([research/TOOLS_AUDIT.md](research/TOOLS_AUDIT.md)) land here too, with the audit number (`A-02`).

- **Small** (≤ ~1 h, easy to revert, not foundation code): the Manager does it right away, **commits only after the full test suite passes**, and logs it in **History** as `DONE`.
- **Big** (everything else: new features, foundation layers, trading behaviour or risk, dependencies, schema, running cost): the Manager adds it under **Open** as `PROPOSED` and waits.
- **Your decision:** change `PROPOSED` to `APPROVED` or `REJECTED` (optionally with a note), or tell the Manager ("approve I-007"). Approved items get built, and then move to History.

---

## Open: waiting for your decision (newest first)

<!-- Template (copy, fill in, newest on top). Ids are sequential: I-001, I-002, …

### I-000 · 2026-10-05 · BIG · PROPOSED

**Problem:** what the Manager keeps doing by hand, or what's missing (1–2 lines, with evidence: how often, tokens/time spent)

**Proposal:** what to build (~5 lines)

**Benefit:** what gets faster, cheaper or better

**Effort:** S / M / L · **Risk:** low / medium / high · **Touches:** paths or layers

**Po ludzku (PL):** one short paragraph in plain Polish for the owner, no jargon (explain or avoid every technical word): **Co jest nie tak:** … **Co proponuję:** … **Co grozi, jeśli nic nie zrobimy:** … **Co może pójść źle przy zmianie:** … **Co zyskujemy:** …

**Your decision:** PROPOSED
-->

### I-009 · 2026-09-29 · BIG · PROPOSED

**Problem:** Four sourced effects from the kick-off research can't be expressed in TSF because expressions have no calendar: month-end flows at the London 4 pm fix (Melvin & Prins 2015, K-algo-002), the turn of the month in indices (Lakonishok & Smidt 1988, McConnell & Xu 2008, K-indices-003), the USDJPY Tokyo fix on gotobi days (Ito & Yamada 2017, K-fx-001) and option-expiry days in NAS100 (Baltussen et al. 2021, K-algo-004). They wait in research/leads.jsonl as `proposed`.

**Proposal:** three functions in the expression compiler (`src/tradelab/strategy/expr.py`), computed from the bar's close time in `session.timezone`: `day_of_month()` (1-31), `trading_days_to_month_end()` (0 on the month's last weekday, holidays ignored) and `nth_weekday(n, day)` (true on e.g. the third Friday). Tests for month and year ends, DST and time zones; STRATEGY_FORMAT.md §3.6. Then four formations: month-end fix reversal, turn-of-month NAS100, gotobi Tokyo fix, opex-week NAS100 range.

**Benefit:** four sourced, cheap-to-test effects become formations; strategies can also use them as filters.

**Effort:** S · **Risk:** low (new names only; nothing existing changes) · **Touches:** src/tradelab/strategy/expr.py (foundation code), docs/STRATEGY_FORMAT.md, tests

**Po ludzku (PL):** **Co jest nie tak:** nasze strategie „widzą” godzinę i dzień tygodnia, ale nie dzień miesiąca, a kilka dobrze opisanych w badaniach zjawisk zależy właśnie od kalendarza: duże przepływy pieniędzy na koniec miesiąca, wzrosty indeksów na przełomie miesięcy, japońskie firmy kupujące dolary w dni „gotobi” (5., 10., 15. … dzień miesiąca) i dni wygasania opcji (trzeci piątek). Dziś nie możemy ich nawet sprawdzić. **Co proponuję:** dodać trzy proste funkcje (dzień miesiąca, ile dni handlowych do końca miesiąca, „n-ty dzień tygodnia w miesiącu”) i cztery formacje, które z nich korzystają. **Co grozi, jeśli nic nie zrobimy:** nic się nie zepsuje, ale cztery obiecujące efekty zostaną nieprzetestowane. **Co może pójść źle przy zmianie:** niewiele, bo to nowe funkcje, a istniejące strategie działają jak dotąd; trzeba uważać na strefy czasowe i koniec roku, dlatego do tego są testy. **Co zyskujemy:** cztery nowe tematy do testów niskim kosztem i kalendarz jako filtr w każdej strategii.

**Your decision:** PROPOSED

---

## History (newest first)

<!-- One line per item: date · id · SIZE · STATUS · what was done or decided · link
2026-10-05 · I-002 · SMALL · DONE · added a timeframe verdict line to BRIEF.md · #41
2026-10-04 · I-001 · BIG · REJECTED · separate news-calendar service (you: "later, after Phase 3")
-->

2026-09-29 · owner · SMALL · DONE · backfill periods 1Y / 3Y / 5Y / 10Y (1M dropped): 1Y for every track first, then 3Y, then 5Y and 10Y only where 3Y is promising (> 0R on ≥ 30 trades); M1 history from the broker since 2016 (`scripts/history_download.py`, one source; research/DATA_SOURCES.md)
2026-09-29 · I-007 · BIG · APPROVED → DONE · `place()` waits up to 2 s for stops the broker attaches after the fill and returns them; `STOPS_MISSING` when they never come; the fake server sends stops late like the real one
2026-09-29 · I-003 · BIG · APPROVED → DONE · the trading day per symbol (17:00 New York; UTC for crypto): D1/H4 on it, `prev_day` default, `price_at` trading days, the real week in synthetic data (A-06, A-18, part of A-09)
2026-09-29 · I-002 · BIG · APPROVED → DONE · backfill periods end where the 6-month holdout begins; `tradelab research holdout family@vN --yes` opens it and records every opening (A-15)
2026-09-29 · I-001 · BIG · APPROVED → DONE · the backtest `Engine` interface: warm-up, every timeframe + M1, next-bar fills with costs as a contract, `sd_r` → a 95% interval in BACKFILL.md (A-16, A-04)
2026-09-29 · I-008 · SMALL · APPROVED → DONE · `tradelab broker accounts` ignores the configured account ID, so a wrong or expired ID no longer blocks the command that finds the right one (`open_broker(need_account=False)`; test with the fake server)
2026-09-29 · I-006 · SMALL · APPROVED → DONE · TA-Lib reference test for 18 indicator outputs (test-only dependency), conventions in STRATEGY_FORMAT.md §3.5 (A-05)
2026-09-29 · I-005 · SMALL · APPROVED → DONE · the Trader's deal cursor never moves back (no growing queries, no duplicate deals); `LAB_HISTORY_GAP` alert when the Lab lost acknowledged rows (A-20, A-21)
2026-09-29 · I-004 · SMALL · APPROVED → DONE · flatten fires on the last bar closing by the cutoff, `W_FLATTEN_EARLY`; `x@TF[n]` counts bars of TF; the mirror test counts signals on their own (A-17, A-19, A-10)
2026-09-29 · A-22 · SMALL · DONE · gitsync publishes and pulls only on `GIT_BRANCH`; on a feature branch it used to push that branch's commits to main (tools audit A-22; commit waits for the owner)
2026-09-29 · A-14 · SMALL · DONE · backfill records M1 bars per month, flags empty and thin months; BACKFILL.md marks 1M preliminary and results under 100 trades (tools audit A-14, A-04; commit waits for the owner)
