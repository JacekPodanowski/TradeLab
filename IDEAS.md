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

### I-015 · 2026-10-02 · BIG · PROPOSED

**Problem:** the Formationer's mini-backtest trades a formation with a 1-ATR stop on its own timeframe. On M5 the round-trip costs are a large part of 1 ATR (USDJPY ≈ 0.5 M5-ATR), so a formation with a real edge loses anyway: in the first full pass (T-12) the two strongest edges, usdjpy_gotobi_prefix_rise (+0.60 ATR, 713 events, q 0.005) and nas100_orb_breakout (+0.44 ATR, q 0.075), lost −0.50R and −0.14R a trade (PF 0.29 for gotobi). We test the stop size, not the claim.

**Proposal:** a cost-aware bracket in the mini-backtest: the stop is at least k × the round-trip cost (k from control/evidence.yaml with bounds, e.g. 5), the target keeps the formation's R multiple, and the result is reported beside today's 1-ATR one. Only formations whose event study already passed decide.formation get it, so it adds no test to the FDR count for the event study; the bracket choice is fixed in advance (one k, not a sweep), so it isn't a search.

**Benefit:** a real edge on a short timeframe is judged on whether it can pay its costs at a sensible stop, not on an arbitrary 1 ATR; the two M5 edges get a fair second look.

**Effort:** S · **Risk:** medium: a wider stop is a second backtest of the same formation (a mild multiple-test; one fixed k keeps it to one); the costs are our model's (A-02, cautious). · **Touches:** `formations/run.py` (mini_backtest, trade_verdict), `control/evidence.yaml` (k with bounds), formations/README.md

**Po ludzku (PL):** **Co jest nie tak:** sprawdzamy formacje z bardzo ciasnym stop-lossem (1 ATR na wykresie 5-minutowym), a przy tak małym stopie koszty transakcji zjadają każdy zysk; dwie formacje z prawdziwą przewagą (jen w dni gotobi, wybicie otwarcia NAS100) wychodzą przez to na minus. **Co proponuję:** dodatkowy test z szerszym stopem, ustalonym z góry jako wielokrotność kosztów, obok obecnego. **Co grozi, jeśli nic nie zrobimy:** odrzucimy dobre pomysły tylko przez zły rozmiar stopu. **Co może pójść źle przy zmianie:** każdy dodatkowy test to szansa na przypadkowy wynik, dlatego tylko jeden, z góry ustalony wariant i tylko dla formacji, które już przeszły test statystyczny. **Co zyskujemy:** uczciwą ocenę, czy przewaga formacji pokrywa koszty.

**Your decision:** PROPOSED

---

## Ideas for later

Not proposals yet: moved from TODO.md on 2026-09-30. When one becomes worth building, write it up under **Open** as `PROPOSED`.

- **VIX as a signal** (not traded): a strategy reads another symbol's values (e.g. `vix@D1 > 25` as a risk-off filter for NAS100 and gold). Needs a VIX source (the broker has no VIX symbol mapped) and cross-symbol data in strategies. Natural gas (`XNGUSD`) could join the symbol policy once the cost model covers it.
- **Alerts to your phone**: today alerts are on the panel's Trader page and in `data/lab/alerts.jsonl`.
- **Partner-message automation**: `tradelab partner draft` (the next draft from the template) and filing a reply's threads automatically, when doing it by hand gets tedious. The shared repo, `receive` and the secret scan are built ([COMMUNICATION.md §7](docs/COMMUNICATION.md#7-the-shared-repo)).
- **Formation discovery** (AI_TEAM.md, Formationer part 2): scan the history for recurring shapes nobody described (e.g. clustering normalised N-bar paths before large moves), write candidates with example charts to `formations/discovered/`, and count every candidate scanned in the FDR total (`data/formations/tests.jsonl`). The Formationer tests described formations since T-08 (2026-09-30).

---

## History (newest first)

<!-- One line per item: date · id · SIZE · STATUS · what was done or decided · link
2026-10-05 · I-002 · SMALL · DONE · added a timeframe verdict line to BRIEF.md · #41
2026-10-04 · I-001 · BIG · REJECTED · separate news-calendar service (you: "later, after Phase 3")
-->

2026-10-01 · I-012 · BIG · APPROVED → DONE · the strategy inverter (T-22): `screen.invert` on the BRIEF's INVERT line, `tradelab strategy invert` (an `_inv` family, origin invert, counted in the ledger); formations get their inverse tested by the Formationer (T-42); every judged version in results/data/invert.csv (T-43)
2026-09-30 · I-011 · BIG · SUPERSEDED · the paired-difference evidence rule became tier 2 of the evidence system (docs/EVIDENCE.md, T-16 to T-20)
2026-10-01 · I-013 · BIG · APPROVED → DONE · (the owner: "do it so it is done professional way", with the backfill rerun) the Formationer's regime is the ATR tercile among the same hour's bars of the previous 60 trading days, earlier bars only; verdicts of the year-tercile study are tested again (`study_v`), each a new FDR trial (T-39; A-12 done). Not built: the optional H4 trend dimension
2026-10-01 · I-010 · BIG · APPROVED (a) → DONE · the Trader places stop and limit entries like the backtester (T-34): one order reading for both (`strategy/orders.py`), pending at the broker with stops and a safety-net expiry, aged per bar (EXPIRED), replaced by a new signal (REPLACED), a fill seen by the poll becomes a tracked position, pending risk counts in the safety limits, kept across a restart; the demo check is T-38
2026-10-01 · I-014 · BIG · APPROVED → DONE · `tradelab trader repair-trades` (T-33): every closed trade in the Lab's journal rebuilt from the broker's deals (the Trader's read-only `GET /deals`, the reconciler's own `close_figures`), a dry run listing what differs and the day totals that move; `--write` stores corrections in `trade_fixes` (backup, one at a time), `read.trades` applies them; the real dry run is T-37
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
