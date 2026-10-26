# Cores and queues: how the Lab's research runs

How the `research` service splits its work over the PC's cores, what each core works on next, what happens when
research sleeps, and what you see on the panel's Research page (the **Cores** card). Owner, 2026-10-06 (TODO
"Rebuild research as one scheduler for the cores", T-61). Code: `src/tradelab/research/scheduler.py` (the workers
and the rule), `research/planners.py` (each lane's queue and the one writer of its results), `research/lanes.py`
(the lanes, `research.cores`), `research/progress.py` (progress and the save-and-stop point), `research/worker.py`
(the coordinator), `dashboard/lab_pages.py` `core_columns` (the card).

## How to use it (agents, the Executor, the owner)

You never start research yourself: **you give the Lab work by writing a file to `main`**, and the lane that owns
it picks it up within minutes (at once after a pull, at most 5 minutes later).

| To get … | Write | Its lane | The answer |
|---|---|---|---|
| a strategy backtested on 1Y/3Y/5Y/10Y | `strategies/<family>/vN.tsf.yaml` (validated) + `control/portfolio.yaml` `{enabled: false}  # under test` | backtests | results/BACKFILL.md, results/data/backtests.csv |
| a claim tested (an edge vs random bars, after costs) | `formations/<id>.yaml` with `status: untested` | formations | the file's `status`/`results`, results/formations/<id>.md |
| a question answered (a filter, a sweep, a cost stress, a placebo) | `control/jobs/<id>.yaml` (RESEARCH.md → Research jobs) | knowledge | results/jobs/<id>.md |
| unnamed shapes before large moves found (formation discovery) | a scan line in `control/discover.yaml` (AI_TEAM.md → Formationer) | knowledge | results/formations/discover/<scan>.md, each candidate counted in the ledger |
| a better version of a family | nothing: the evolver's climb takes every family whose backfill earns it by itself | evolver | results/EVOLUTIONS.md, EVOLVER.md, a new `vN` file |

- **Link the test to its knowledge rule**: `**Tested by:** job <id>` (or `formation <id>`, `strategy <family>`) in
  the rule, and the answer's one line is written under it by itself (Results into knowledge, below).
- **Jump the queue:** "Run next" on the Research page, or `tradelab research backfill --next family@vN`.
- **Run a job again:** change its file (a comment is enough): a job runs once per file content.
- **Watch it:** the Research page's Cores card (live; its headline: every task still to do and when all are done,
  from each lane's learned seconds per year of data: `Scheduler.left()`; the evolver counts only its current
  stage); `tradelab research status` (each core's task); a cloud
  session reads `results/LAB.md` (which commit the Lab runs) and the answers above.
- **Give the PC back:** the panel's **Sleep this PC** (1-12 h) or zzz (2 h), or `tradelab research sleep --for 3h`:
  the PC helper's tasks save their places and go back to the VPS, which keeps researching ([VPS.md → The PC
  helps](VPS.md#the-pc-helps-phase-2)). **Pause the VPS's research:** the Research page's **Pause VPS research** or
  `tradelab research off --for 3h` on the VPS: every task saves its place and the heavy work stops; **Resume VPS
  research** (or the time running out) resumes it.
- **Don't:** run long research by hand in a shell while the service runs (the shell commands are for one-off
  checks), edit `data/research/` or `data/evolver/` state files, or change `research.cores` above 5 without the owner.

## The idea

All research moves forward **at the same time**, on **at most 6 of the PC's 8 cores** (`research.cores`), so the PC
stays usable:
**one scheduler, one task shape, one rule.**

- **Six workers, one per core** (`research.cores`): long-lived processes. A worker belongs to no kind of work: it
  runs the task it is handed (CPU only: a backtest, an event study) and sends the result back. Workers write no
  state files.
- **Every piece of research is a task** of one shape, a few minutes at most: a backfill cell, one run of a research
  job, one backtest unit of an evolver search, one formation test, the weekly calibrator or bar check.
- **Planners, one per lane, in the coordinator**: they say what comes next and record each result. All writing
  happens in that one process, so nothing needs a lock.

## The rule: a core serves its own lane first

| Core | Lane | Works on |
|---|---|---|
| 1 | **backtests** | the backfill grid: every strategy version × symbol × timeframe on 1Y / 3Y / 5Y / 10Y (results/BACKFILL.md) |
| 2 | **formations** | the Formationer: formation tests, several side by side on free cores (results/formations/) |
| 3 | **evolver** | the evolver's climb (better versions step by step), one backtest unit per task (results/EVOLUTIONS.md) |
| 4 | **knowledge** | research jobs in `control/jobs/` (filters, placebos, cost stress, sweeps: tests of what we know), one run per task; the weekly evidence calibrator and bar data check; the formation-discovery scans (`control/discover.yaml`, one task each) |
| 5, 6 | any lane | the task that has waited longest |

- A free core takes **its own lane's next task**. Only when its lane has none does it help: it takes the task of
  the lane that has waited longest ("helping <lane>" on the card).
- Cores 5 and 6 (any core past 4) always take the longest-waiting task, whatever its lane.
- Tasks are short, so a core that helps comes back to its own lane **within one task**. No lending, no budget, no
  waiting for a borrower: the limit is simply the number of workers.
- A lane may have several tasks in flight when they're independent (backfill cells, job runs, the evolver's units
  of one stage, formation tests: owner 2026-10-06, a test still running counts as never tested (p = 1) in the
  others' FDR correction, so side by side is only stricter; a formation and its inverse never run together). An
  **exclusive** task (the calibrator, the bar check) runs alone in its lane: the
  lane gets no other task until it ends, and it starts only once the lane's other tasks have ended.
- A **spare** task is free-time work (owner, 2026-10-06: the 5Y/10Y backfill of a track whose 3Y isn't promising):
  a core takes it only when no lane, its own included, has another task waiting. A planner lists its spare tasks
  last; a running spare task is never stopped for new work (it is short).

## Each lane's queue: what comes next

A planner builds its queue the same way every time, so what the card shows is the real order:

| Lane | Order |
|---|---|
| backtests | `Backfill.queue`: a stopped cell first (it resumes), then priority rows ("Run next" on the Research page), then the shortest period first (1Y, 3Y, then 5Y/10Y once 3Y earns them), in the library's order; then the 5Y/10Y of the tracks 3Y didn't earn them, as `spare` tasks (free time: a core takes one only when no lane has other work) |
| formations | `formations.run.queue` (several taken at once): a test interrupted mid-way, then the untested, then the ones whose verdict came from an older study (re-tests), then the wider-stop tests, last a test that errored on an earlier day |
| evolver | the running chain's units of the current stage (a variant × track on train or check); between stages (and between chains) the planner decides itself: the daily lifecycle, the next stage once every unit is in, the next family to climb (10Y-positive first by 10Y total, then 3Y and 5Y-positive by 5Y total; docs/EVOLUTION.md §4). A family climbs once per base version and cost model. While 1Y/3Y backfill cells from an older cost model are left, it waits (`backfill.evolver_waits`) |
| knowledge | the calibrator and the bar check when their week is due (short, first, so job runs never starve them), then the next formation-discovery scan not run yet (alone in the lane, one at a time once every filed candidate has its verdict; a failed one again the next day), then every unanswered research job's runs (`control/jobs/*.yaml`, file order) |

### When a task can't run, fails or has nothing to do

- **A backfill cell whose bars the broker can't deliver right now** (the Trader offline, the broker disconnected or
  rate limiting): backfill periods end before the 6-month holdout, so their bars are cached long ago. The cell runs
  on the cached bars (`backtest/run.py` `ensure`: a warm-up reaching before the broker's history runs on what is
  cached, a month runs on its cached bars). Only a month with **no** cached bars at all waits; that cell goes to the
  **back of the line**, the lane takes the next cell at once, and waiting cells are retried only when nothing else is
  left (then at most every 5 minutes).
- **A research job that can't run** (a strategy it names was archived, a key it doesn't know) is **refused** with its
  reason in `results/jobs/<id>.md` and never runs again until its file changes.
- **A task that fails** is recorded by its planner (a failed cell, a run's error, a search refused, a formation's
  error verdict) and the core takes the next task **at once**. A lane whose planning itself breaks shows the error
  and looks again later; the other lanes go on.
- **Nothing to do**: a lane looks again every **5 minutes**, and at once when a pull brings new commits to `main`
  (new jobs, strategies, formations). A lane with work looks again after each of its results and at least every
  minute.

## Sleep: the research stops, its place saved, the Lab goes light

Research is **asleep** when it is OFF: the panel's **Pause VPS research** (1-12 h), `tradelab research off`, or the
schedule in `control/research.yaml` (the panel's Sleep and zzz put only the PC helper to sleep since 2026-10-11). Then (owner, 2026-10-06) research and all heavy work stop and the Lab uses as
little of the PC as it can:

1. **Each running task saves its place, then stops** (`research/progress.py`, at its next progress step):
   - a backtest (a backfill cell, a job run, an evolver unit) saves the engine's state after the month it reached;
     next time it resumes from that month with the same numbers (`backtest(resume=...)`; a stopped backfill cell
     is `paused` with its dates kept, first in the queue);
   - a formation test saves the event-study tracks it finished; once its FDR trial is recorded it finishes instead
     (a few minutes of mini-backtests), so the trial is never counted twice;
   - the bar check keeps the months it checked; the calibrator (seconds) runs again.
   The saved places live in `data/research/checkpoints/<lane>/`. A task that hasn't stopped within 10 minutes is
   killed and starts over.
2. **The worker processes end**: no research process, no research memory, no research CPU.
3. **The other heavy work waits**: the bar cache's hourly top-up, the WebHarvester's free agents (the coordinator
   writes the `paused` flag in its folder: no agent starts, a running one is stopped and its topic waits, nothing
   counted), and the analyzer's scheduled runs (a due BRIEF or nightly run happens once the Lab wakes).
   What keeps running is light: the coordinator's check every 30 s, lab-sync (the Trader's status and journal; the
   Trader keeps trading), git sync and the panel.
4. **Waking**: fresh workers start and the stopped tasks resume where they saved their place.

New code on `main` stops research the same way (every task saves its place), then the service exits and Docker
starts it on the new code. A `docker stop` / restart gives the tasks 50 of the service's 60 seconds
(`stop_grace_period` in docker-compose.yml) to save their places; one still running then starts over.

## What the panel shows

The Research page's **Cores** card is live: one column per core, side by side. On top the task on that core **now**
(its lane, or "helping <lane>"), its title and a progress bar in **10% steps** measured by the work itself (a
backtest's months, a formation's tracks, the bar check's month files); a task that can't measure itself (the
calibrator) shows only since when it runs. Below it, **the next 3 tasks that core will take** (its lane's, or, when
its lane is empty, the longest-waiting lanes', each with its lane's name). An idle core shows "free".

**Asleep**, each core shows the task it stopped **greyed out with a zzz** (and how far it had come), or "asleep";
the Research mode card says the tasks saved their places and the workers stopped.

The card asks `/p/research/cores?v=<the version it shows>` every 2 s; the server answers **204 No Content** while
nothing changed (htmx keeps the card; an idle Lab costs one small file read) and the new card when it did, so a task
appears within ~2 s of its start without reloading the page. The version is the scheduler's `seq`, which goes up on
every event (a task started, ended, stopped, a 10% step), its run, and ON/OFF.

The coordinator writes `data/research/status.json` on every event: `cores: [{n, lane, now: {title, lane, kind,
helping, progress, started_at, need_mb}, stopped, held, next: [{title, lane}]}]`, `cores_limit`, `cores_in_use`,
`cores_local`, `cores_pc`, `asleep`, `workers`, `seq`, `run`, `lanes` (each lane's running count, its next 3, why it's
idle, its last result), `memory` and `occupancy` ([Memory](#memory-the-tasks-share-the-ram)), and the fields the
CLI, the BRIEF and the status bar read (`current_job`, `jobs_running`, `last_result`, `idle_reason`,
`jobs_waiting`, `waiting`, `topup`).

## Idle: the workers end

Awake with no task running and none waiting for 2 minutes (`IDLE_EXIT_S`), the scheduler ends its worker processes
(their memory is free) and starts them again at the next step that has a task (a planner looks again every 5 minutes
at most, or at once after a pull). Sleep does the same at once.

## Memory: the tasks share the RAM

Owner, 2026-10-11 (T-116): the VPS keeps **all its cores** (`LAB_CORES`, 4, also with YES on the VPS (YES uses ~0.03 core); any number works)
and never cuts them to save RAM. Until then one heavy task (2.3 GB on 2026-10-10) sized every worker, and the VPS ran
1 worker for a week. Now the tasks share `LAB_RAM_MB` the way the cores share the lanes. Code:
`research/memory.py` (the model and the budget), `Scheduler(budget=...)` (the admission).

- **Each task's memory is measured**: its worker resets its high-water mark before the task and sends the task's
  own peak with its result (`run_task`; the PC helper ignores the extra field, its tasks teach nothing here). A task
  that failed or was stopped teaches its peak too (T-162: a heavy task that errored used to teach nothing).
- **What a task needs is learned** from the peaks of earlier tasks like it, the most alike first: kind + family +
  timeframe + period (`Task.size`, set by the planners), then kind + timeframe + period, kind + timeframe, kind. The
  estimate is the highest of the last 20 peaks at that level, +15%; nothing measured yet: 600 MB.
  `data/research/memory.json` keeps them.
- **A task starts only when it fits**: room = `LAB_RAM_MB` - 400 MB (the coordinator) - the headroom (10% of
  `LAB_RAM_MB`, at least 256 MB: never planned, so a peak above its estimate lands there and not on the cap) - what
  each running task holds (its estimate, or what its worker uses now when that is more) - each idle worker (~200 MB).
  A core looks up to 12 tasks deep into the lanes, in the usual order, for one that fits.
- **One unmeasured task at a time** (T-162): a task nothing like it was measured yet (its estimate is the 600 MB
  guess) starts only while no other unmeasured task runs, so two unknown heavy tasks never meet; its peak is learned
  first.
- **The memory guard** (T-162, `Scheduler._guard`): every step the coordinator reads each worker's memory; when the
  workers and the coordinator hold 92% of `LAB_RAM_MB`, the task holding the most is stopped at once (its worker
  ends, the task goes back to its queue needing 1.5× what it really held). It counts as a death (`MAX_DEATHS`). The
  kernel's OOM kill at the cap, which could take the coordinator and restart the whole service, no longer comes first.
- **A heavy task takes several slots**: the first task that doesn't fit is **reserved** ("held" on the card,
  `memory.reserved` in the status): the memory is kept for it, up to all of it. While it waits, a free core takes
  only a task that **doesn't delay it** (EASY backfilling): one that will still fit beside the heavy task once its
  room is free, or one expected to end before then (from the lanes' learned seconds per year of data). When nothing
  else runs, a task starts even if its estimate is over the room: alone is the most room there is.
- **The PC helper** takes the task that needs the most memory first (then the most years), so with the PC on the
  heavy tasks go there; with the PC off for days the VPS runs them itself, as above.
- **A worker still holding over 600 MB after its task** (Python keeps its heap) is started fresh.
- **Without a memory limit** (the PC's own Lab) there is no budget: every free core takes a task, as before.

**How full the cores are** (`Scheduler.occupancy()`, the status's `occupancy`, and every hour a line in
`data/research/occupancy.jsonl`): `avg_busy` (the VPS's cores running a task, on average, while there was work),
`idle_while_waiting` (cores idle while a task waited), `held_share` (the share of that time a heavy task waited for
memory), `wait_mean_s` / `wait_p90_s` (from a task entering its lane's next tasks to its start, on any core).

Before and after, simulated on the scheduler itself (`tests/unit/test_research_memory.py` `simulate`: 60 tasks of 10
minutes, one every 30 s, small 450 MB, heavy 2300 MB). The old rule gave 1 worker in every case:

| Mix | Cores, RAM | Busy cores before → after | Mean wait before → after |
|---|---|---|---|
| 1 in 10 heavy | 4, 5632 MB | 1.0 → 3.96 | 4.8 h → 57 min |
| 1 in 3 heavy | 4, 5632 MB | 1.0 → 3.49 | 4.8 h → 66 min |
| all heavy | 4, 5632 MB | 1.0 → 2.0 | 4.8 h → 2.2 h |
| 1 in 10 heavy | 3, 3072 MB | 1.0 → 2.5 | 4.8 h → 1.8 h |

The live numbers: `occupancy` in the status and `data/research/occupancy.jsonl`.

## Results into knowledge

Every test a knowledge rule's `**Tested by:**` names (`job <id>`, a `control/jobs/<id>.yaml` path, `*` allowed,
`formation <id>`, `strategy <family>`) gets its current answer as one line under it: a job's answer, a formation's
verdict, a strategy's finished backfill periods (mean R per trade ±90%, trades):
`**Result (job placebo-orb, 2026-10-07):** … → results/jobs/placebo-orb.md`, replacing that test's earlier line,
dated by the test itself. A job or a verdict writes its line the moment it ends; the coordinator checks every named
test every 10 minutes (`knowledge.sync_results`; by hand: `tradelab knowledge results`). Moving a rule to worked.md or failed.md stays a decision. The
Lab publishes `knowledge/` with its results (`git.publish_paths`).

## The PC helper

On the VPS (`LAB_MODE=vps` with a `LAB_TOKEN`), the PC's `helper` service adds cores to this scheduler while the PC
is on (owner, 2026-10-10; the link, the back-off, Full power and the owner's setup: [VPS.md → The PC
helps](VPS.md#the-pc-helps-phase-2)). Code: `research/remote.py` (the VPS side: the `Hub` of leases and its HTTP
door), `research/helper.py` (the PC side), `Scheduler(remote=hub)`.

- **The PC's cores are extra cores** after the VPS's own (`Slot.remote`; "PC 1", "PC 2" … on the card), as many as
  the helper offers now; none while it is away, on other code, or research sleeps. They belong to no lane.
- **They take the heaviest task they may run**: among each lane's next 12 tasks, the backtest unit that needs the
  most memory ([Memory](#memory-the-tasks-share-the-ram)), then the most years of data (a 10Y cell, an evolver unit,
  a job run), once the VPS's own cores have taken theirs; a spare task
  only when nothing else waits. Formation tests (their worker records the FDR trial in the VPS's ledger) and
  exclusive tasks never leave the VPS.
- **A lost lease is not a death**: a PC core whose lease isn't renewed for 2 minutes gives its task back to the queue
  (no `MAX_DEATHS` count); a worker that died on the PC or a helper restart counts as a death, like here. A task
  the helper refuses (a file differs) runs on the VPS's cores from then on.
- **Sleep** stops the PC's tasks the same way: each saves its place, which travels back with its result; the
  planner keeps it as for any core. The PC's own Sleep (`data/helper/sleep.json`) does the same for the PC alone;
  a task that hasn't stopped after 40 s comes back as `returned` (requeued, no death).
- **Time**: each lane learns its seconds per year of data on each machine (`rates`; `rates_pc` from the PC's tasks;
  a lane the PC hasn't run yet uses the VPS's rate times the other lanes' PC/VPS ratio). `left()` gives `eta_vps_s`
  (the VPS's cores alone), `eta_pc_s` (with the helper's usual cores, also while it is away) and `eta_s` (the cores
  there are now); each task in the status carries `vps_s` / `pc_s`.

## Settings and keeping it running

```yaml
# control/bot.yaml
research:
  cores: 6        # all research together: this many worker processes, one per core (owner, 2026-10-06)
backfill:
  workers: 4      # only a shell's batch (`tradelab research backfill`, a job run by hand): backtests side by side
```

- **A change of `research.cores`**: the service notices it within 30 s, every task saves its place, and it
  starts again with that many workers.
- **The machine's limits** (`.env`, [VPS.md](VPS.md); `research/resources.py`): `LAB_CORES` overrides
  `research.cores` (and caps the container's CPUs) and is always the number of workers; with `LAB_RAM_MB` (or a
  container memory limit) the tasks share the memory ([Memory](#memory-the-tasks-share-the-ram), below).
  `LAB_DISK_GB` stops the bar top-up while data/ is over it. The status's `resources` shows the numbers and why.
- **A worker that dies** (out of memory) or that the memory guard stops: its task goes back to its queue, the worker
  starts again, logged; with a memory budget the task needs 1.5× its estimate (or 1.5× what its worker was seen
  holding, when that is more) from then on (at most all the room). After 3 deaths
  (`MAX_DEATHS`) the task is recorded as an error ("too big for LAB_RAM_MB") and its lane moves on.
- **New code on `main`**: every task saves its place, the service exits, Docker starts it on the new code.
- **A crashed service** (any of the Lab's containers): `scripts/lab_watchdog.py` starts it again within 5 minutes
  (cron on the VPS, [DOCKER.md](DOCKER.md)).
- **A broken `control/bot.yaml`** (a merge in progress): the workers keep its last good settings (`tradelab/botcfg.py`).
- **A shell** (`tradelab research job`, `tradelab research backfill`, the evolver and Formationer commands) runs the
  same code in one process (`jobs.step`, `Backfill.run_batch`, `Evolver.step`, `formations.step`), side by side
  through `evolver/pool.run`; the Formationer and the evolver take their locks, so a shell and the service never
  test the same thing at once.

Details of each kind of work: [RESEARCH.md](RESEARCH.md) (backfill, jobs, formations), [EVOLUTION.md](EVOLUTION.md)
(the evolver).
