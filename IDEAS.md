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

### I-014 · 2026-10-01 · BIG · APPROVED

**Problem:** we have fixed the Trader's reconciler at least once (the deal cursor, A-20), but nobody re-checked the trade rows the old code had already written. The partner did this after their fix (TB-1 #6): a dry run found 21 of 243 rows wrong and 4 days' totals moved.

**Proposal:** a one-off tool, `tradelab trader repair-trades`: rebuild every closed trade from the broker's deals (looked up by position id, with the reconciler's own classification), book P/L on each trade's real close date, and print the rows that differ. Dry run by default; writing needs `--write`, refuses while the Trader runs, and backs the database up first.

**Benefit:** the analyzer and the demo's forward outcomes (the calibrator, promote / retire) read correct history, not what an old bug wrote.

**Effort:** M · **Risk:** medium: it writes the Trader's journal (only with `--write`, after a backup). · **Touches:** `node/` and `execution/` (foundation code), `cli.py`, tests with planted wrong rows

**Po ludzku (PL):** **Co jest nie tak:** kiedy poprawiliśmy błąd w zapisywaniu zamkniętych transakcji, stare, źle zapisane wiersze zostały jak były. **Co proponuję:** narzędzie, które odbudowuje każdą zamkniętą transakcję z historii brokera i pokazuje różnice; zapisuje dopiero na wyraźne polecenie i po kopii zapasowej. **Co grozi, jeśli nic nie zrobimy:** statystyki i decyzje o strategiach mogą opierać się na błędnych danych. **Co może pójść źle przy zmianie:** narzędzie zmienia dziennik Tradera, więc błąd w nim mógłby go popsuć; dlatego domyślnie tylko pokazuje i zawsze robi kopię. **Co zyskujemy:** pewność, że historia transakcji jest zgodna z brokerem.

**Your decision:** APPROVED (2026-10-01, the owner: "add it to TODO as a task"). It is T-33 in TODO.md: the trades live in the Lab's journal, so the tool runs on the Lab (the deals through the Trader) and writes corrections to their own table instead of the Trader's database.

### I-013 · 2026-10-01 · BIG · PROPOSED

**Problem:** the Formationer's baseline (tools audit A-12) puts each bar in a volatility regime by ranking its ATR among **all** bars of its calendar year at that hour, including bars that come later. That is a look-ahead: in March the regime already "knows" December's volatility. It can make a formation's edge look different (usually better) than a live trader could have had. The partner proposed the clean version (TB-1 #18): define the regime only from what was known at that moment.

**Proposal:** the ATR tercile against a trailing window (the last 60 trading days at that hour) instead of the calendar year; optionally a second dimension, a trend label from closed H4 bars. Re-test the 34 formations under it as new tests (they count in BH's total), and compare the verdicts with the year-tercile pass.

**Benefit:** formation verdicts a live trader could actually have used; one optimistic bias removed.

**Effort:** M · **Risk:** medium: every formation's verdict may change, and the re-test adds 34 tests to the FDR count. · **Touches:** `src/tradelab/formations/study.py` (the regime), its tests, docs/AI_TEAM.md (the Formationer), research/TOOLS_AUDIT.md A-12

**Po ludzku (PL):** **Co jest nie tak:** gdy sprawdzamy formacje, dzielimy rynek na spokojny / średni / nerwowy, porównując każdy dzień z całym jego rokiem, także z miesiącami, które dopiero nadejdą; to "zaglądanie w przyszłość". **Co proponuję:** porównywać tylko z ostatnimi 60 dniami, czyli z tym, co było wtedy naprawdę wiadomo, i przetestować formacje jeszcze raz. **Co grozi, jeśli nic nie zrobimy:** formacja może wyglądać lepiej niż w prawdziwym handlu. **Co może pójść źle przy zmianie:** werdykty formacji mogą się zmienić, a dodatkowe testy podnoszą wymagania statystyczne. **Co zyskujemy:** wyniki, którym można ufać, bo nie korzystają z wiedzy o przyszłości.

**Your decision:** PROPOSED

### I-012 · 2026-09-30 · BIG · APPROVED

**Problem:** when a strategy or formation is clearly negative (after ≥ 100 trades the whole 90% interval of E is below 0, so it's marked `AVOID`), we only drop or retire it. Nobody checks whether the opposite trade pays. Example: pdh_pdl_sweep, 638 in-sample trades, E −0.24R ±0.11 (costs v1).

**Proposal:** add an "invert" check at the screen tier (docs/EVIDENCE.md, gate `screen.invert`). It fires when a family or formation is clearly negative **and** its loss before costs is clearly bigger than its costs per trade. (Costs are paid on the flipped trades too: E(inverted) ≈ −E(before costs) − costs, so a loser that loses mainly to costs has a losing flip as well.) The Manager or a research job then creates an inverted version: long ↔ short, the stop and target mirrored, the same filters and exits. It is backtested as its own candidate. Its result is never estimated by flipping the sign of R, because swapping the stop and target changes R, and stop moves and trailing don't mirror cleanly. The flip counts as a variant tried in the ledger (FDR) and goes through the decide tier like any new version. The evolver can't invent rules, so an inverted version is a new family (`<base>_inv`, `lineage.origin: invert`). Our formations already have one such pair: the Asian-range breakout and its false-break twin, the "Judas swing".

**Benefit:** a strong, systematic loser can become a winner for the cost of one extra backtest, and dead ends get a second look.

**Effort:** M · **Risk:** medium: costs usually eat the flip, and every flip adds a test to the FDR count. · **Touches:** a research job type or a Manager routine, `strategies/<base>_inv/`, `strategy/validate.py` (the new `origin: invert`, foundation code), the evidence ledger, docs/EVIDENCE.md (the screen tier)

**Po ludzku (PL):** **Co jest nie tak:** gdy strategia wyraźnie traci, tylko ją wyłączamy i nie sprawdzamy, czy odwrotne zagranie (sprzedaż zamiast kupna i odwrotnie) by zarabiało. **Co proponuję:** gdy strategia pewnie traci i jej strata przed kosztami jest wyraźnie większa niż koszty transakcji, automatycznie tworzyć jej odwróconą wersję i testować ją jak każdą nową strategię. **Co grozi, jeśli nic nie zrobimy:** możemy przeoczyć dobre zagranie ukryte w złej strategii. **Co może pójść źle przy zmianie:** koszty (spread, prowizja) płaci się też w odwróconej wersji, więc zwykle ona też traci; każdy taki test dolicza się do liczby prób, przez co wymagania rosną. **Co zyskujemy:** z mocnego przegranego czasem robi się zwycięzca, kosztem jednego testu.

**Your decision:** APPROVED (2026-09-30, the owner: "add it as the next task"). It is T-22 in TODO.md and starts once T-16 has built the ledger.

---

### I-011 · 2026-09-30 · BIG · PROPOSED

**Problem:** the evolver's evidence rule checks the parent's own margin: its E must be known to within ±0.1R (95%) before any change is tried. In the first real pass (T-06, 2026-09-30) this refused 6 of 7 families (±0.11R to ±0.37R). But a change is decided by the difference between parent and variant, not by the parent alone. A filter or a one-step tune shares most of its trades and days with the parent, so their difference is known far more precisely than either E. The rule's own words in `control/evolution.yaml` say "a change needs a CI that separates it from the parent by this much".

**Proposal:** keep ≥ 100 parent trades. Replace the gate "the parent's 95% half-width ≤ 0.1R" with "the 95% half-width of the paired, day-clustered difference ≤ 0.1R" (`evolver/stats.difference`, already computed for every variant). It would be checked on each candidate in-sample and again out of sample. Keep everything else: BH over every variant ever tried, the out-of-sample thresholds, the neighbours, the holdout. Measure first: on the costs-v2 pass, how many candidates would pass the new gate, and how their out-of-sample results compare. T-15's 36 months already helps under today's rule.

**Benefit:** families with few trades (index_orb, london_breakout_au) can be tuned when a change is clearly measurable. The rule then measures what it's meant to measure.

**Effort:** S · **Risk:** medium: it changes a statistics rule. For a change that removes many trades the difference is less precise, and the rule is stricter there. For a change that keeps most trades it is looser than today. · **Touches:** `evolver/search.py`, `evolver/stats.py`, docs/EVOLUTION.md §3

**Po ludzku (PL):** **Co jest nie tak:** zanim program spróbuje ulepszyć strategię, sprawdza, czy jej wynik jest znany z dokładnością ±0,1R, a przy naszej zmienności to wymaga 500–1400 transakcji, więc prawie każdą strategię odrzuca. **Co proponuję:** mierzyć dokładność różnicy między starą a nową wersją, a nie samej starej: obie grają prawie te same transakcje w te same dni, więc różnicę widać dużo wyraźniej. **Co grozi, jeśli nic nie zrobimy:** strategie z małą liczbą transakcji nigdy nie zostaną ulepszone. **Co może pójść źle przy zmianie:** dla zmian, które niewiele zmieniają, próg będzie łagodniejszy niż dziś, więc łatwiej przepuścić przypadkowy wynik; resztę zabezpieczeń (poprawka na wiele prób, test na nowszych danych) zostawiamy. **Co zyskujemy:** zasada sprawdza to, co naprawdę decyduje o zmianie.

**Your decision:** SUPERSEDED (2026-09-30): the owner dropped the precision gate and asked for the three-tier evidence system, [docs/EVIDENCE.md](docs/EVIDENCE.md) (T-16 to T-20). The paired difference this item proposes is tier 2's test there.

---

### I-010 · 2026-09-30 · BIG · APPROVED

**Problem:** since T-10 the backtester fills stop and limit entry orders (`open.<side>.order.type: stop | limit`), but the Trader still turns every signal into a market order (`execution/trading.py`). A strategy with pending entries would backtest one way and trade another: a limit entry fills better in the backtest than at market live. No strategy uses them today.

**Proposal:** either (a) the Trader places pending orders: the order's price from the signal bar, `expire_bars` as the broker order's expiry, the stop and target attached, the reconciler aware of pending orders (the cTrader adapter already places and cancels them); or (b) `tradelab validate` refuses stop / limit entries in files that can reach `control/portfolio.yaml`, so they stay research-only.

**Benefit:** breakout (stop) and pullback (limit) entries become testable ideas without a silent backtest–live gap.

**Effort:** (a) M, (b) S · **Risk:** (a) medium (trading behaviour), (b) low · **Touches:** (a) `execution/trading.py`, `node/`; (b) `strategy/validate.py` (foundation code either way)

**Po ludzku (PL):** **Co jest nie tak:** program do testów na historii umie już złożyć zlecenie „kup, gdy cena dojdzie do X” (zlecenie oczekujące), a bot na prawdziwym koncie wciąż kupuje od razu po bieżącej cenie. **Co proponuję:** albo nauczyć bota składać takie zlecenia tak samo jak test, albo zablokować strategie z takimi zleceniami, dopóki bot tego nie umie. **Co grozi, jeśli nic nie zrobimy:** strategia z takim zleceniem wyglądałaby w teście lepiej, niż zarabiałaby naprawdę. **Co może pójść źle przy zmianie:** przy wariancie (a) nowy rodzaj zleceń w bocie to nowe błędy (zlecenie wiszące za długo, niezsynchronizowane); wariant (b) jest bezpieczny, ale odkłada tę możliwość. **Co zyskujemy:** uczciwe testy strategii z wejściem „na przebicie” lub „na cofnięcie”.

**Your decision:** APPROVED, option (a) (2026-10-01, the owner: "add I-010 option a to TODO as a task"). It is T-34 in TODO.md.

---

## Ideas for later

Not proposals yet: moved from TODO.md on 2026-09-30. When one becomes worth building, write it up under **Open** as `PROPOSED`.

- **VIX as a signal** (not traded): a strategy reads another symbol's values (e.g. `vix@D1 > 25` as a risk-off filter for NAS100 and gold). Needs a VIX source (the broker has no VIX symbol mapped) and cross-symbol data in strategies. Natural gas (`XNGUSD`) could join the symbol policy once the cost model covers it.
- **Alerts to your phone**: today alerts are on the panel's Trader page and in `data/lab/alerts.jsonl`.
- **Partner-message automation**: `tradelab partner draft` (the next draft from the template) and filing a reply's threads automatically, when doing it by hand gets tedious. The shared repo, `receive` and the secret scan are built ([COMMUNICATION.md §7](docs/COMMUNICATION.md#7-the-shared-repo)).
- **Formation discovery** (AI_TEAM.md, Formationer part 2): scan the history for recurring shapes nobody described (e.g. clustering normalised N-bar paths before large moves), write candidates with example charts to `formations/discovered/`, and count every candidate scanned in the FDR total (`data/formations/tests.jsonl`). The Formationer tests described formations since T-08 (2026-09-30).
- **Formation mini-backtest per timeframe cost**: a 1-ATR stop on M5 is often smaller than the round-trip cost (USDJPY: costs ≈ 0.5 M5-ATR), so an M5 formation with a real edge can still lose. A cost-aware bracket (stop ≥ k × costs) would test the claim, not the stop size; decide after the first full pass.

---

## History (newest first)

<!-- One line per item: date · id · SIZE · STATUS · what was done or decided · link
2026-10-05 · I-002 · SMALL · DONE · added a timeframe verdict line to BRIEF.md · #41
2026-10-04 · I-001 · BIG · REJECTED · separate news-calendar service (you: "later, after Phase 3")
-->

2026-09-30 · Part 1 · BIG · APPROVED → DONE · Phase 1: execution (config/costs.yaml, sizing rounded down, the safety limits, orders with stops re-sent or closed, position manager with catch-up after gaps, reconciler with OFFLINE_ exits), the Trader trading the bundle on the demo; the Lab's journal tables, reader and version hash registry (E_HASH_CHANGED). Found live and fixed: cTrader refuses deal windows over a week or ending at its (lagging) clock; spot subscriptions per track hit rate limits
2026-09-29 · owner · SMALL · DONE · backfill periods 1Y / 3Y / 5Y / 10Y (1M dropped): 1Y for every track first, then 3Y, then 5Y and 10Y only where 3Y is promising (> 0R on ≥ 30 trades); M1 history from the broker since 2016 (`scripts/history_download.py`, one source; research/DATA_SOURCES.md)
2026-09-29 · I-009 · BIG · APPROVED → DONE · calendar functions `day_of_month()`, `trading_days_to_month_end()`, `nth_weekday(n, day)` and four formations: month_end_fix_reversal, nas100_turn_of_month, usdjpy_gotobi_prefix_rise, nas100_opex_pin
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
