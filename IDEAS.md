# IDEAS: improving TradeLab

The Manager (TradeLab's AI) writes ideas here for making TradeLab better: automating work it keeps doing by hand, better data for analysis, saving tokens, fixing oddities, new strategies and research. The results of its daily **tools audit** ([research/TOOLS_AUDIT.md](research/TOOLS_AUDIT.md)) land here too, with the audit number (`A-02`).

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

### I-025 · 2026-10-12 · BIG · PROPOSED

**Problem:** the For you question "keep IC Markets, or move to Pepperstone EU?" rests on published spreads (research/owner/pepperstone-vs-ic-markets.md: averages against minimums, undated pages). The spread logger is built (T-136, `tradelab spreads log`) but has no place to run 24/7: a new Lab service is a change to how the system runs.

**Proposal:** one service in docker-compose.yml, profile `vps`: `spreads: {<<: *app, profiles: [vps], container_name: tradelab-spreads, volumes: [.:/repo], command: ["tradelab", "spreads", "log"], cpu_shares: 128, mem_limit: 256m}` (one asyncio process, two WebSockets, ~3 MB of samples a day in data/brokers/spreads/); lab-sync publishes its hourly results/brokers/ like every result. It needs a second Open API app (approval up to 3 business days) authorised for both demo accounts, its pair as `SPREADS_CTRADER_*` in `.env.vps`. Stopped after the 14 days.

**Benefit:** the broker choice for real money made on measured spreads by New York hour and live swaps, and config/costs.yaml's spread and rollover factors checked against two brokers.

**Effort:** S · **Risk:** low (read only: the code sends no order request; its own token pair, the Trader's is refused) · **Touches:** docker-compose.yml, `.env.vps`

**Po ludzku (PL):** **Co jest nie tak:** wybór brokera opiera się na cenach z ich stron, które bywają nieaktualne i nieporównywalne. **Co proponuję:** mały program na VPS przez 14 dni co minutę zapisuje rzeczywiste spready obu brokerów (nic nie kupuje ani nie sprzedaje); potrzebuje osobnej aplikacji Open API i jej kluczy. **Co grozi, jeśli nic nie zrobimy:** decyzja o prawdziwych pieniądzach na niepewnych liczbach. **Co może pójść źle przy zmianie:** nic dla Tradera: ma własne klucze, a te same klucze program odrzuca. **Co zyskujemy:** zmierzony koszt każdego symbolu o każdej godzinie u obu brokerów.

**Your decision:** PROPOSED

### I-024 · 2026-10-12 · BIG · APPROVED (parts 1–4) · PROPOSED (part 5)

**Problem:** the climb and the switch accept a change only when it wins on both total R and R a trade, so a quality filter (fewer, better trades) and a widening (more trades, slightly thinner) are both blocked, and the switch has no margin for luck (supertrend v5/v6, gold Donchian v2: 2026-10-11).

**Proposal:** the design [docs/superpowers/specs/2026-10-12-swing-score-design.md](docs/superpowers/specs/2026-10-12-swing-score-design.md): (1) a swing score (total R ÷ the swing of daily R: profit at equal swing); (2) the climb and the switch judged by it, with a luck margin and a cost guard; (3) each family sized to an equal swing on the demo (0.25–3× the $100, monthly, `control/sizing.yaml`); (4) the climb may add symbol groups and timeframes, not only drop them; (5) later: the evolver invents filters, exits and entries from the engine's vocabulary, the noise test inventing too.

**Benefit:** the Lab looks for the cleanest version on the most markets, and the sizing turns cleanliness into money; switches stop happening on noise.

**Effort:** L (parts 1–4), part 5 M then L · **Risk:** medium (sizing touches the Trader; no shadow step, owner 2026-10-12) · **Touches:** evolver/, research/candidates.py, execution/risk.py, node/bundle.py, control/evidence.yaml

**Po ludzku (PL):** **Co jest nie tak:** dziś nowa wersja strategii wygrywa tylko, gdy ma i większy zysk łączny, i większy zysk na transakcję, więc dobre filtry (mniej, ale lepszych transakcji) i rozszerzenia na nowe rynki przepadają, a zamiana wersji może nastąpić przez czysty przypadek. **Co proponuję:** jedna miara „zysk przy równym ryzyku wahań”, do niej dopasowana wielkość pozycji każdej strategii (czystsza strategia dostaje więcej, maks. 3×), ewolucja może dodawać rynki, a później sama wymyślać filtry i wyjścia. **Co grozi, jeśli nic nie zrobimy:** ewolucja dalej odrzuca dobre zmiany, a strategie handlują na zbyt małej liczbie rynków. **Co może pójść źle przy zmianie:** większa swoboda wyszukiwania to większe ryzyko dopasowania do szumu; chroni test na losowych cenach (tryb „cień” pominięty na polecenie właściciela, 2026-10-12). **Co zyskujemy:** więcej zysku z tego samego ryzyka i więcej transakcji z tych samych pomysłów.

**Your decision:** parts 1–4 APPROVED (owner, 2026-10-12: option B, "choose the best for research and the best for results"); part 5 PROPOSED

### I-023 · 2026-10-11 · BIG · DONE (APPROVED 2026-10-12, built as T-128)

**Problem:** "Proven" (knowledge/README.md) asks only for an interval above 0. A long-only version in a decade of rising prices passes that by riding the drift: the timing placebo (job timing-placebo-winners, 2026-10-11) shows xauusd_h4_donchian@v1 and xauusd_h4_breakout_ema@v1 earn no more over 10Y than entering long at **any** moment their EMA 200 filter allows (p 0.14 and 0.29), yet they count as 2 of the 4 proven.

**Proposal:** a one-sided version (long only or short only) counts as proven only when it also beats the timing placebo (p ≤ 0.05) on 5Y and 10Y; two-sided versions keep today's rule. The score in PLAN.md would drop from 4 to 2 by the letter (index_orb and supertrend pass every placebo); the gold breakouts become "candidates: the drift". A statistics rule, so yours to decide.

**Benefit:** the 10 proven strategies before real money are 10 edges, not 10 bets on gold or bitcoin going up; a drift strategy is still allowed, sized and judged as one.

**Effort:** S (one line in knowledge/README.md and INVENTOR.md; the placebo job exists) · **Risk:** low · **Touches:** knowledge/README.md, the Proven count

**Po ludzku (PL):** **Co jest nie tak:** dwie z czterech "udowodnionych" strategii na złocie zarabiają głównie dlatego, że złoto przez 10 lat rosło; test pokazał, że kupowanie w dowolnym momencie (z tym samym filtrem trendu) daje prawie to samo. **Co proponuję:** strategia grająca tylko w jedną stronę liczy się jako udowodniona dopiero, gdy wybiera momenty lepiej niż losowe wejścia. **Co grozi, jeśli nic nie zrobimy:** licznik 10 strategii będzie zawyżony, a przy odwróceniu trendu złota obie stracą naraz. **Co może pójść źle przy zmianie:** licznik spadnie z 4 do 2, cel odsunie się w czasie. **Co zyskujemy:** prawdziwe przewagi zamiast jednego zakładu na wzrost złota.

**Your decision:** APPROVED (owner, 2026-10-12). Built by T-128 (TODO.md). The owner also asked for a separate long-term research section (PLAN.md direction 9), so a drift strategy is judged on its own terms there, not dropped.

## Ideas for later

Not proposals yet: moved from TODO.md on 2026-09-30. When one becomes worth building, write it up under **Open** as `PROPOSED`.

- **Two or three free research agents at once, kept apart by tags** (owner, 2026-10-06; only if one agent turns out too slow): each topic in research/topics.yaml gets `tags:` for the sites or site groups it will use (`reddit`, `tradingview`, `github`, `ssrn`, `mql5` …); the harvester starts the top waiting topic whose tags share none with a running topic, up to `free_research.agents_at_once` (control/agents.yaml, the owner's), so two agents never hit Reddit (or any one site) together and never research the same ground. A topic without tags runs alone. *Po ludzku:* zamiast jednego darmowego badacza naraz mogłyby pracować dwa lub trzy, ale nigdy na tej samej stronie (np. dwa na Reddicie naraz = blokada); Python pilnuje tego etykietami tematów.

- **VIX as a signal** (not traded): a strategy reads another symbol's values (e.g. `vix@D1 > 25` as a risk-off filter for NAS100 and gold). Needs a VIX source (the broker has no VIX symbol mapped) and cross-symbol data in strategies. Natural gas (`XNGUSD`) could join the symbol policy once the cost model covers it.

---

## History (newest first)

<!-- One line per item: date · id · SIZE · STATUS · what was done or decided · link
2026-10-05 · I-002 · SMALL · DONE · added a timeframe verdict line to BRIEF.md · #41
2026-10-04 · I-001 · BIG · REJECTED · separate news-calendar service (you: "later, after Phase 3")
-->

2026-10-10 · I-022 · BIG · APPROVED (owner, 2026-10-10) → DONE: phase 1 (T-87), 2 the PC helper (T-88), 3 the PC's panel (T-89), 4 ops files (T-90); switched on by the owner (TODO.md → For you) · TradeLab 24/7 on a VPS shared with a web-hosting project (3 of 4 cores at most, giving way to it; RAM and disk caps in .env; the Trader and the WebHarvester VPS only, the Trader's failover manual only); the PC Lab becomes a helper that leases the VPS coordinator's tasks over Tailscale (back-off while the owner uses the PC, a Full power button, time estimates per machine); one panel on the PC reading the VPS, the VPS page replaced by the separate VPS Manager app (owner, 2026-10-10); managed only from the cloud (control/ops/, no local agent) · docs/VPS.md
2026-10-09 · I-019 · BIG · APPROVED → DONE (T-79, 2026-10-10: `job: metalabel`) · a second, shallow model learns which of a strategy's trades to skip (meta-labelling; purged CPCV folds; a filter job first)
2026-10-09 · I-020 · BIG · APPROVED → DONE (T-82, 2026-10-11: the climb's noise test, decide.climb_noise) · the search run on 100 shuffled price paths (A-27 part 3), after the climb (T-69) and a cost estimate; the 0.02 threshold stays the owner's. **The estimate** (measured 2026-10-11): a climb backtest on train ≈ 9 CPU-s on the VPS, the shuffled path adds 0-2 s; a null chain that finds nothing ≈ 10-50 backtests, so 100 paths ≈ 10 CPU-h ≈ 3 h on the VPS's 4 cores (≈ 10 h if the nulls climb as long as a real chain), and a failing test stops after a few paths; the task's 0.5 h a chain was ~10 times too high, so the full design runs: 100 paths, train only, every family, run before a pick is written
2026-10-09 · I-021 · BIG · APPROVED → PLAN.md direction 8 (T-81) · formation discovery: unnamed recurring shapes as candidates in formations/discovered/, every candidate counted in the multiple-testing total
2026-10-09 · the evolver's search rule · DECIDED (owner, brainstorm: "replace its search") · the step-by-step climb (TODO T-69) replaces the +0.10R finding bar, LORD++ and CPCV search: a step counts when it beats the current best on the 7 training years (total and R a trade higher, ≥ 1 standard error, most years) and an evolution is kept only if it also holds on the last 3 years before the holdout; the gates before trading are unchanged
2026-10-09 · I-018 · MEDIUM · APPROVED → TODO T-72 · a formation with a good verdict becomes a strategy by MANAGER.md task 4's recipe, written and backfilled by the Lab
2026-10-09 · I-017 · MEDIUM · APPROVED → TODO T-71 · the Lab switches to a better version by the rule and drafts the compendium entry's numbers; the Manager writes why it worked
2026-10-09 · I-016 · MEDIUM · APPROVED → TODO T-70 · results/SINCE.md: what changed since the Manager's and the Inventor's last run, the decisions left, one card per inbox file
2026-10-02 · loss limit in backtests · DECIDED (owner: "backtester should not have loss limit") · never: backtests take every trade to measure the raw edge; loss limits stay the Trader's live safety (STRATEGY_FORMAT.md §3.10, RESEARCH.md, tools audit A-24)
2026-10-02 · I-015 · BIG · APPROVED → DONE · (owner: "I approve any improvements to formation testing") a cost-aware bracket: an edge whose 1-ATR trade doesn't confirm is traded once more with a stop of 5 × its round-trip costs (1.5–4 ATR), fixed in advance, the better verdict counts; older verdicts get only this backtest, no new event study
2026-10-02 · evolver minimum effect · DECIDED (owner: "+0.1 is good enough") · decide.evolver_finding's min_effect_r 0.15 → 0.10R; the rules' version EVIDENCE_V 2, so every family is searched again (cached backtests reused)
2026-10-02 · A-13 bar check · DONE (owner: research improvements without real risk) · weekly suspect-bar report results/DATA.md (broken bars, wick spikes, jumps), report only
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
