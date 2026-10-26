# IDEAS: improving TradeLab

The Executor (TradeLab's AI) writes ideas here for making TradeLab better: automating work it keeps doing by hand, better data for analysis, saving tokens, fixing oddities, new strategies and research. The results of its daily **tools audit** ([research/TOOLS_AUDIT.md](research/TOOLS_AUDIT.md)) land here too, with the audit number (`A-02`).

- **Small** (≤ ~1 h, easy to revert, not foundation code): the Executor does it right away, **commits only after the full test suite passes**, and logs it in **History** as `DONE`.
- **Big** (everything else: new features, foundation layers, trading behaviour or risk, dependencies, schema, running cost): the Executor adds it under **Open** as `PROPOSED` and waits.
- **Your decision:** change `PROPOSED` to `APPROVED` or `REJECTED` (optionally with a note), or tell the Executor ("approve I-007"). Approved items get built, and then move to History.

---

## Open: waiting for your decision (newest first)

### I-028 · 2026-10-24 · BIG · PROPOSED (the AI team: the owner's decision): a reserve plan, so one silent routine doesn't stop the work

**Problem:** the whole day's research hangs on one routine. The Inventor last ran 2026-10-21 23:20 UTC; since then the Day plan is still 10-22's (all its bets answered by 10-22 12:10), the Executor has run seven times with "no new day plan, waits on the next plan", and the Lab's research queue is empty (results/LAB.md: "the cores are free", `tradelab doctor`: queue 0) while the free agents are down too. Three days of six cores and seven Executor runs produced nothing, with no rule allowed to fill the gap.

**Proposal:** (1) INVENTOR.md: every Day plan ends with **Reserve**: 2-3 more bets written like the others (exact builds, decision rules, their own budget), the ones it would run next. (2) EXECUTOR.md Task A: when every bet of the Day plan is answered and the plan is older than 30 h (the Inventor missed a night), build the next Reserve bet, at most one a run and within its budget, log it under the bet as usual; off-reserve work stays the Inventor's. (3) docs/AI_TEAM.md one line. No code: the doctor already names the silent routine (T-201).

**Benefit:** the cores keep testing new ideas the Inventor already judged, at the same statistics and budget, instead of sitting idle for days; the Executor's runs build instead of waiting.

**Effort:** S (three role-file paragraphs, one run) · **Risk:** low (the reserve bets are the Inventor's own, written in advance with their rules; the Executor still invents nothing) · **Touches:** INVENTOR.md, EXECUTOR.md, docs/AI_TEAM.md

**Po ludzku (PL):** **Co jest nie tak:** cała praca badawcza czeka na jednego agenta (Inventora); gdy nie uruchomi się przez trzy dni, Executor siedem razy z rzędu nie ma nic do zrobienia, a sześć rdzeni VPS stoi bezczynnie. **Co proponuję:** Inventor do każdego planu dnia dopisuje 2-3 zapasowe zakłady (dokładnie opisane, z regułami decyzji); gdy plan jest stary ponad 30 godzin, Executor buduje następny zapasowy zakład, jeden na uruchomienie, w ramach budżetu. **Co grozi, jeśli nic nie zrobimy:** każda przerwa jednego agenta to stracone dni testów. **Co może pójść źle przy zmianie:** niewiele: zapasowe zakłady to pomysły samego Inventora z regułami spisanymi z góry, Executor dalej nic nie wymyśla. **Co zyskujemy:** rdzenie zawsze testują nowe pomysły, a praca idzie dalej, nawet gdy jeden agent milczy.

**Your decision:** PROPOSED

### I-027 · 2026-10-18 · BIG · APPROVED (owner, 2026-10-18) → T-176 (the AI team): every routine runs `tradelab todo check` before its commit

**Problem:** TODO.md is the team's shared map, and its rules (sections in order, no id twice, History at most 10 lines, slot headings) break a little in almost every run: this run's own History line made it 11 and only `tradelab todo check` (T-172, 2026-10-17) caught it. The check exists and `tradelab doctor` shows it, but no role file asks for it before a commit, so a broken TODO.md waits for the Keeper's next look (up to 12 hours) while every other routine reads it. T-172's History line says the role files' line waits for the owner's approval; nothing asked for that approval until now.

**Proposal:** one line in the end-of-run steps of INVENTOR.md, DEVELOPER.md, EXECUTOR.md, KEEPER.md and RESEARCHER.md: "run `tradelab todo check` before the commit; fix what it names". No code: the check is built and clean on today's file.

**Benefit:** TODO.md stays readable for every routine at every run; the Keeper's runs stop spending time on others' bookkeeping slips.

**Effort:** S (five lines, one run) · **Risk:** none (read only; a second of each run) · **Touches:** INVENTOR.md, DEVELOPER.md, EXECUTOR.md, KEEPER.md, RESEARCHER.md

**Po ludzku (PL):** **Co jest nie tak:** wspólna lista zadań (TODO.md) co chwilę łamie swoje własne zasady, bo agenci zapominają o porządku; narzędzie, które to sprawdza, już jest, ale żaden agent nie musi go uruchamiać. **Co proponuję:** jedna linijka w instrukcji każdego z pięciu agentów: przed zapisem zmian uruchom sprawdzenie listy i popraw to, co wskaże. **Co grozi, jeśli nic nie zrobimy:** bałagan w liście trwa do następnej wizyty Keepera i myli pozostałych agentów. **Co może pójść źle przy zmianie:** nic: sprawdzenie tylko czyta plik. **Co zyskujemy:** zawsze czytelna lista zadań dla całego zespołu.

**Your decision:** APPROVED (owner, 2026-10-18) → T-176

### I-026 · 2026-10-15 · BIG · APPROVED (owner, 2026-10-15) → T-156

**Problem:** since the CI went (2026-10-14) every agent tests only what its change reaches, and red tests land on `main` between runs: on 2026-10-15 the Keeper found one (test_the_library_runs_on_synthetic_bars) and the Inventor spent part of its run fixing two. Nobody owns a red test, so the next agent that touches nearby code trips over it and pays for it.

**Proposal:** the Lab runs the full suite once a night on the newest `main` (the research container, the cores' quietest hour, `pytest -q -n 2`, as `tradelab ops ask pytest path=tests` does), writes `results/TESTS.md` (the commit, passed / failed, each red test with the last commit touching its file and that commit's author), and `tradelab doctor` fails on a red one. **The team change:** the Keeper's run reads it first; a red test becomes the Keeper's own small fix when it is a data file (`test_schema[...]`) or a one-line expectation, else a task in an Opus slot for the agent whose commit broke it (KEEPER.md, EXECUTOR.md, docs/AI_TEAM.md: one line each).

**Benefit:** `main` is green every morning; the Inventor's and the Developer's runs go to inventing and building, not to others' red tests.

**Effort:** S (one Lab schedule entry, one report, one doctor check, three doc lines) · **Risk:** low (read only; a few CPU-minutes a night) · **Touches:** research/ (a nightly task), doctor.py, KEEPER.md, EXECUTOR.md, docs/AI_TEAM.md

**Po ludzku (PL):** **Co jest nie tak:** od kiedy nie ma CI, zepsute testy trafiają na `main` i naprawia je ten agent, który akurat na nie wpadnie, kosztem swojej pracy. **Co proponuję:** VPS co noc uruchamia wszystkie testy na najnowszym kodzie i zapisuje wynik w jednym pliku; Keeper rano go czyta i albo sam naprawia drobny błąd, albo daje zadanie agentowi, którego zmiana go zepsuła. **Co grozi, jeśli nic nie zrobimy:** Inventor i Developer dalej tracą czas na cudze błędy, a błąd może tygodniami psuć wyniki. **Co może pójść źle przy zmianie:** nic groźnego: VPS tylko czyta kod, kilka minut procesora w nocy. **Co zyskujemy:** zawsze zielony `main` i jasne, kto co naprawia.

**Your decision:** APPROVED (owner, 2026-10-15) → T-156

### I-025 · 2026-10-12 · BIG · REJECTED (owner, 2026-10-18)

**Problem:** the For you question "keep IC Markets, or move to Pepperstone EU?" rests on published spreads (research/owner/pepperstone-vs-ic-markets.md: averages against minimums, undated pages). The spread logger is built (T-136, `tradelab spreads log`) but has no place to run 24/7: a new Lab service is a change to how the system runs.

**Proposal:** one service in docker-compose.yml, profile `vps`: `spreads: {<<: *app, profiles: [vps], container_name: tradelab-spreads, volumes: [.:/repo], command: ["tradelab", "spreads", "log"], cpu_shares: 128, mem_limit: 256m}` (one asyncio process, two WebSockets, ~3 MB of samples a day in data/brokers/spreads/); lab-sync publishes its hourly results/brokers/ like every result. It needs a second Open API app (approval up to 3 business days) authorised for both demo accounts, its pair as `SPREADS_CTRADER_*` in `.env.vps`. Stopped after the 14 days.

**Benefit:** the broker choice for real money made on measured spreads by New York hour and live swaps, and config/costs.yaml's spread and rollover factors checked against two brokers.

**Effort:** S · **Risk:** low (read only: the code sends no order request; its own token pair, the Trader's is refused) · **Touches:** docker-compose.yml, `.env.vps`

**Po ludzku (PL):** **Co jest nie tak:** wybór brokera opiera się na cenach z ich stron, które bywają nieaktualne i nieporównywalne. **Co proponuję:** mały program na VPS przez 14 dni co minutę zapisuje rzeczywiste spready obu brokerów (nic nie kupuje ani nie sprzedaje); potrzebuje osobnej aplikacji Open API i jej kluczy. **Co grozi, jeśli nic nie zrobimy:** decyzja o prawdziwych pieniądzach na niepewnych liczbach. **Co może pójść źle przy zmianie:** nic dla Tradera: ma własne klucze, a te same klucze program odrzuca. **Co zyskujemy:** zmierzony koszt każdego symbolu o każdej godzinie u obu brokerów.

**Your decision:** REJECTED (owner, 2026-10-18)

## Big developments: the Developer's projects, up to three (owner chooses one)

The Developer keeps up to three really big ideas here, at most one new one a run and never forced: whole new subsystems for the app (DEVELOPER.md, Mode B). **Your decision:** mark the one you want `CHOSEN` (or `REJECTED`); the Developer then splits it into parts in PLAN.md → Directions and builds it part by part.

### D-01 · The Book: strategies judged and sized as one portfolio · CHOSEN (owner, 2026-10-18): managed by the Researcher → PLAN.md direction 11 · all six parts built 2026-10-21

**Problem:** every strategy is proven, switched and sized on its own, but the money comes from the book. Correlation was found by hand: the four gold longs lost together in 2020-22 (job gold-bear-2020-22) and would size as four edges. Our five proven strategies are thin one by one (keltner and tokyo fail or barely pass 3x slippage); nobody measures whether together they make a strong book, or whether a sixth adds anything.

**The subsystem:** a portfolio layer between the backfill and the Trader. Parts, in order: (1) **daily R streams** of every candidate version (the backfill cells already hold each trade: results/data/daily_r.csv); (2) **the map**: correlation and clusters of the streams over 10Y and in the bad years (gold 2020-22, 2022), results/BOOK.md; (3) **the marginal test**: a candidate is worth trading when it raises the book's swing score at equal swing (paired, with its standard error), a gate beside today's per-strategy proof, so a weak-alone but uncorrelated edge gets in and a strong but duplicate one waits; (4) **allocation**: hierarchical risk parity or equal risk contribution inside the owner's caps, replacing the equal-swing weights of control/sizing.yaml (I-024 part 3), a cluster capped like one strategy (the gold-longs idea in For you, made general); (5) **the book's own exam**: its placebo (every member on random entries together), worst drawdown in days, the years the trend fell; (6) a panel card. Code: research/book.py (new), research/sizing.py, analyzer/reports.py, evidence/ (one gate, `decide.book_marginal`); the Trader only through control/sizing.yaml.

**Why it makes money:** thin uncorrelated edges together have a far higher swing score than any alone (an equal-weight book's score grows with the square root of its uncorrelated members), so the same risk earns more, and correlated bets stop doubling drawdowns. It also sharpens the owner's real-money decision: a proven book, not ten separate tickets.

**Effort:** about 5 Developer runs (parts 1-3: 2; part 4: 1; parts 5-6: 2) · **Risk:** medium (allocation changes what the Trader risks, through sizing only; the new gate loosens no existing rule)

**Po ludzku (PL):** **Co jest nie tak:** każdą strategię oceniamy i wymiarujemy osobno, a pieniądze zarabia cały portfel; to, że cztery strategie na złocie to jeden zakład, odkryliśmy ręcznie. **Co proponuję:** warstwę portfela: dzienne wyniki każdej strategii, mapa, które chodzą razem, test „czy ta nowa strategia poprawia cały portfel”, podział ryzyka, w którym grupa podobnych strategii liczy się jak jedna, i egzamin całego portfela. **Co grozi, jeśli nic nie zrobimy:** w złym roku kilka strategii traci naraz, a słabe, ale niezależne strategie odrzucamy, choć poprawiłyby wynik. **Co może pójść źle przy zmianie:** zły podział ryzyka zmieni wielkość pozycji na demo; zmiany idą tylko przez control/sizing.yaml i Twoje limity. **Co zyskujemy:** więcej zysku z tego samego ryzyka i jasna odpowiedź przed prawdziwymi pieniędzmi: ile zarabia cały portfel.

### D-02 · The Event Lab: scheduled market events as a new source of edge · CHOSEN, APPROVED (owner, 2026-10-25) → PLAN.md For the Developer, T-204

**Part 1 of 4 done 2026-10-26** (T-204): the calendar, its loader, its checker and the way a year's dates get in (config/events/, docs/EVENTS.md). Part 2 (the engine) is T-207; the release dates themselves need a machine that can reach the official pages (T-206, PC only).

**Problem:** our edges are price patterns and clock times (opens, fixes, month ends), but the biggest scheduled moves of the year are the central-bank and data releases (FOMC, CPI, NFP, ECB, BoJ), and we can't see them: no strategy can trade the pre-FOMC drift (Lucca & Moench 2015, a published, long-lived effect in US indices), none can stand aside in the news minutes our costs hate (audit A-24), and the Formationer can't study a move around an event. (I-001, a news-calendar service, was put off until after Phase 3 on 2026-10-04; this is a file, not a service.)

**The subsystem:** (1) **the calendar**: config/events/<year>.yaml, every scheduled event from 2016 with its exact time (FOMC, CPI, NFP, PCE, GDP, ECB, BoE, BoJ, US holidays and half days, OPEX, index rebalances), built from the official published schedules (the Fed's, the BLS's, the ECB's: free, no API), checked by a script and topped up yearly; only times, never forecasts or values, so no new price source (the one-data-source rule is about bars: the owner confirms); (2) **the engine**: `event(name)`, `minutes_to(name)`, `minutes_since(name)` in expressions, point in time, the same in the backtest and the Trader (the bundle carries the calendar); (3) **the Formationer**: an event study per event type and symbol (the move before, during, after), each a ledger trial; (4) **a news-avoid filter job** for every family (does standing aside 30 minutes around the big releases raise its score?); (5) **event strategies**: pre-FOMC drift on US500 and NAS100, post-CPI continuation, ECB-day EURUSD, invented by the Inventor from (3).

**Why it makes money:** a published effect with a reason (pre-FOMC: a large share of the US equity premium earned in the 24 hours before the announcement, 1994-2011) and a family of rules few retail platforms code cleanly; and every existing family may earn more by skipping the minutes where spreads explode.

**Effort:** about 4 Developer runs (the calendar and its checker 1, the engine 1, the Formationer and the filter jobs 1, the Trader's bundle 1) · **Risk:** low to medium (a wrong event time is a wrong test: the checker compares each year's dates with the official lists; the Trader part changes the bundle)

**Po ludzku (PL):** **Co jest nie tak:** nasze strategie nie widzą najważniejszych zaplanowanych wydarzeń rynku (decyzje Fed, inflacja, raport z rynku pracy), więc nie mogą ani na nich zarabiać, ani ich unikać. **Co proponuję:** plik z kalendarzem wszystkich takich wydarzeń od 2016 (z oficjalnych harmonogramów, bez płatnych źródeł), funkcję „ile minut do wydarzenia” w strategiach, badanie ruchu cen wokół każdego typu wydarzenia i filtr „przeczekaj wiadomości” dla każdej strategii. **Co grozi, jeśli nic nie zrobimy:** omijają nas znane, opisane w badaniach zyski (np. wzrost indeksów przed decyzją Fed), a nasze strategie dalej wchodzą w rynek w minutach najdroższych spreadów. **Co może pójść źle przy zmianie:** błędna godzina wydarzenia da błędny test; chroni to skrypt porównujący daty z oficjalnymi listami. **Co zyskujemy:** nowe źródło przewagi i tańsze transakcje istniejących strategii.

### D-03 · The Execution Lab: pay less to trade the same signals · CHOSEN, APPROVED (owner, 2026-10-15) → PLAN.md direction 10, T-157 to T-160

**Problem:** our proven edges are thin against costs: index_orb breaks even at 2-3 points of slippage (A-25), keltner_breakout fails 3x slippage on 10Y, tokyo_fix_gotobi keeps +0.026R at 3x. Each enters with a market or stop order at the most crowded moment, and the backtester models one cost per symbol and hour, never a smarter order. A tenth of an R saved on every trade is worth more than most filters we test.

**The subsystem:** (1) **the measured cost model**: the demo's real fills (the journal's spread and slippage by order type, minute and symbol) and the spread logger (T-137) fitted into config/costs.yaml's hours, refreshed monthly, with their intervals: the backtester's costs stop being a guess; (2) **passive orders in the backtester**: a limit entry at the signal price ± k ticks, waiting n bars, filled only when the price trades through it (a touch is no fill), the missed trades counted; (3) **execution as a variant**: each proven version tested with market / limit-and-wait / limit-then-market, a research job kind `job: execution`, whose winner must keep the edge (the missed trades are often the best ones: the job measures that); (4) **the Trader**: the same order reading (strategy/orders.py already shares stop and limit entries with the backtester), a limit-then-market fallback with its timeout; (5) results/EXECUTION.md: what each family pays now and what it would pay.

**Why it makes money:** costs are the one part of every trade we control. Half a point saved at NAS100's open doubles index_orb's margin over its break-even; keltner's H1 tracks may pass the stress test; edges refused as "too thin after costs" (many in failed.md) get a second look.

**Effort:** about 5 Developer runs (part 1: 1; parts 2-3: 2; part 4: 1, the owner's approval: it changes how orders reach the broker; part 5: 1) · **Risk:** medium-high in part 4 (orders at the broker: never self-approved), low in parts 1-3 (research only)

**Po ludzku (PL):** **Co jest nie tak:** nasze sprawdzone strategie zarabiają mało na transakcję, a koszty (spread, poślizg) zjadają dużą część zysku, bo wchodzimy zleceniem rynkowym w najbardziej zatłoczonych minutach. **Co proponuję:** zmierzyć prawdziwe koszty z konta demo, nauczyć backtester zleceń z limitem ceny (realistycznie: dotknięcie ceny to jeszcze nie wypełnienie), sprawdzić dla każdej strategii, który sposób wejścia zarabia najwięcej, a potem, za Twoją zgodą, nauczyć tego Tradera. **Co grozi, jeśli nic nie zrobimy:** cienkie strategie przy wyższych kosztach na prawdziwym koncie przestaną zarabiać. **Co może pójść źle przy zmianie:** zlecenia z limitem czasem się nie wypełnią i ominą najlepsze transakcje; test mierzy to, zanim cokolwiek trafi do Tradera. **Co zyskujemy:** ten sam sygnał, niższy koszt, więcej strategii powyżej progu opłacalności.

## Ideas for later

Not proposals yet: moved from TODO.md on 2026-09-30. When one becomes worth building, write it up under **Open** as `PROPOSED`.

- **VIX as a signal** (not traded): a strategy reads another symbol's values (e.g. `vix@D1 > 25` as a risk-off filter for NAS100 and gold). Needs a VIX source (the broker has no VIX symbol mapped) and cross-symbol data in strategies. Natural gas (`XNGUSD`) could join the symbol policy once the cost model covers it.

---

## History (newest first)

<!-- One line per item: date · id · SIZE · STATUS · what was done or decided · link
2026-10-05 · I-002 · SMALL · DONE · added a timeframe verdict line to BRIEF.md · #41
2026-10-04 · I-001 · BIG · REJECTED · separate news-calendar service (you: "later, after Phase 3")
-->

2026-10-12 · I-024 · BIG · APPROVED (owner, 2026-10-12; part 5 2026-10-13) → parts 1–4 DONE (T-119 to T-122, T-126 2026-10-16: the swing score, the climb and switch by it, equal-swing sizing on the demo in `mode: auto`, the climb adds groups and timeframes); part 5 → T-144 (part 1 the invented filters DONE, part 2 exits and entries in TODO.md Later) · the climb, the switch and the sizing judged by profit at equal swing · docs/superpowers/specs/2026-10-12-swing-score-design.md
2026-10-12 · I-023 · BIG · APPROVED (owner, 2026-10-12) → DONE (T-128) · a one-sided version (long or short only) counts as proven only if it also beats the timing placebo (p ≤ 0.05) on 5Y and 10Y; two-sided versions keep today's rule; the gold breakouts became "candidates: the drift" (knowledge/README.md, INVENTOR.md)
2026-10-10 · I-022 · BIG · APPROVED (owner, 2026-10-10) → DONE: phase 1 (T-87), 2 the PC helper (T-88), 3 the PC's panel (T-89), 4 ops files (T-90); switched on by the owner (TODO.md → For you) · TradeLab 24/7 on a VPS shared with a web-hosting project (3 of 4 cores at most, giving way to it; RAM and disk caps in .env; the Trader and the WebHarvester VPS only, the Trader's failover manual only); the PC Lab becomes a helper that leases the VPS coordinator's tasks over Tailscale (back-off while the owner uses the PC, a Full power button, time estimates per machine); one panel on the PC reading the VPS, the VPS page replaced by the separate VPS Manager app (owner, 2026-10-10); managed only from the cloud (control/ops/, no local agent) · docs/VPS.md
2026-10-09 · I-019 · BIG · APPROVED → DONE (T-79, 2026-10-10: `job: metalabel`) · a second, shallow model learns which of a strategy's trades to skip (meta-labelling; purged CPCV folds; a filter job first)
2026-10-09 · I-020 · BIG · APPROVED → DONE (T-82, 2026-10-11: the climb's noise test, decide.climb_noise) · the search run on 100 shuffled price paths (A-27 part 3), after the climb (T-69) and a cost estimate; the 0.02 threshold stays the owner's. **The estimate** (measured 2026-10-11): a climb backtest on train ≈ 9 CPU-s on the VPS, the shuffled path adds 0-2 s; a null chain that finds nothing ≈ 10-50 backtests, so 100 paths ≈ 10 CPU-h ≈ 3 h on the VPS's 4 cores (≈ 10 h if the nulls climb as long as a real chain), and a failing test stops after a few paths; the task's 0.5 h a chain was ~10 times too high, so the full design runs: 100 paths, train only, every family, run before a pick is written
2026-10-09 · I-021 · BIG · APPROVED → PLAN.md direction 8 (T-81) · formation discovery: unnamed recurring shapes as candidates in formations/discovered/, every candidate counted in the multiple-testing total
2026-10-09 · the evolver's search rule · DECIDED (owner, brainstorm: "replace its search") · the step-by-step climb (TODO T-69) replaces the +0.10R finding bar, LORD++ and CPCV search: a step counts when it beats the current best on the 7 training years (total and R a trade higher, ≥ 1 standard error, most years) and an evolution is kept only if it also holds on the last 3 years before the holdout; the gates before trading are unchanged
2026-10-09 · I-018 · MEDIUM · APPROVED → TODO T-72 · a formation with a good verdict becomes a strategy by EXECUTOR.md task 4's recipe, written and backfilled by the Lab
2026-10-09 · I-017 · MEDIUM · APPROVED → TODO T-71 · the Lab switches to a better version by the rule and drafts the compendium entry's numbers; the Executor writes why it worked
2026-10-09 · I-016 · MEDIUM · APPROVED → TODO T-70 · results/SINCE.md: what changed since the Executor's and the Inventor's last run, the decisions left, one card per inbox file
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
