# The VPS Lab: TradeLab 24/7 on a shared VPS

The owner's plan (2026-10-10, IDEAS.md I-022): the Lab, the Trader and the WebHarvester run **24/7 on a VPS**. The
PC Lab becomes a **helper** that lends its cores when it is on, and it is used for development and testing. The
project is managed **fully from the cloud**: there is no local agent any more. This doc holds the design, the
settings and the step-by-step move.

## The design (all phases)

| Phase | What | State |
|---|---|---|
| 1 | **VPS mode**: one compose file, `LAB_MODE=local\|vps` in `.env`; cores, RAM and disk limits from `.env`; the Trader in the Lab's compose file on the VPS; autodeploy and watchdog by cron; the move (bars, database, state, token) | **done** (T-87) |
| 2 | **The PC helps**: the VPS coordinator leases tasks to the PC helper over a private link; automatic back-off while the owner uses the PC; a **Full power** button (all cores for 1-12 h, the opposite of Sleep); a separate time estimate per machine ("PC + VPS" and "VPS only") | **done** (T-88), [below](#the-pc-helps-phase-2) |
| 3 | **One panel** (on the PC until 2026-10-17, now on the VPS: [below](#the-panel-on-the-vps-owner-2026-10-17)): the panel reads the VPS through a small token-protected `lab-api`; the VPS's resources and limits are in the separate VPS Manager app (Sprzety/VPS), linked from the panel | **done** (T-89), [below](#the-pcs-panel-reads-the-vps-phase-3) |
| 4 | **Cloud-only management**: `control/ops/<id>.yaml` runs allowlisted checks on the VPS (tests in the container, status, log tails) with the answer in `results/ops/<id>.md`; HEALTH carries disk, RAM and restarts; no more Local agent tasks | **done** (T-90), [below](#checks-from-the-cloud-phase-4) |

**Why the PC helps instead of taking over.** The research service already has one coordinator (the planners, the
only writer of every state file and of git) and stateless workers (`research/scheduler.py`). The PC simply adds
more workers to the VPS coordinator. There is one writer, no handover and no merge conflicts, and the VPS cores keep
working while the PC is on. If the PC disappears, the tasks it held go back to the queue when its lease runs out
(a few minutes of work lost at most). The helper runs a clean checkout of `main`, never the development folder.
It gets its bars from the VPS, never from the broker: only the Trader logs in.

**The private link** (phase 2/3) is Tailscale: a free app on the PC and the VPS that puts them on one private
network. Nothing new is exposed to the internet. Before it is set up, the panel is reached through an SSH tunnel (the move, step 7).

**One token, one address, one port per service** (agreed by T-88 and T-89, 2026-10-11). Every service on the link
checks the same secret, `LAB_TOKEN` (`Authorization: Bearer <LAB_TOKEN>`; a long random string in `.env`, so the
VPS Manager's push gives the VPS the same one), and binds only to the VPS's Tailscale address:

| Key | Where | What |
|---|---|---|
| `LAB_TOKEN` | `.env` (both) | the one secret of the link; empty = every service on the link stays off |
| `LAB_LINK_HOST` | `.env.vps` | the VPS's Tailscale address (100.x.y.z) the services publish their ports on; empty = 127.0.0.1 (nothing reachable) |
| `LAB_VPS_HOST` | `.env` (PC) | the VPS's Tailscale name or address, as the PC reaches it (e.g. `vps1`) |
| `LAB_API_PORT` | both | `7778`: the `lab-api` the PC's panel reads and writes through (phase 3, T-89) |
| `LAB_HELPER_PORT` | both | `7779`: the research coordinator's helper link, which leases tasks to the PC helper (phase 2, T-88) |

## The settings (.env on the PC, .env.vps for the VPS)

| Key | PC (`local`) | VPS (`vps`) | What it does |
|---|---|---|---|
| `LAB_MODE` | `local` | `vps` | `local`: the Lab never commits or pushes, it only fetches `main` and fast-forwards when nothing local is in the way (agent sessions work in that checkout) and leaves `results/LAB.md` and `SINCE.md` to the VPS |
| `COMPOSE_PROFILES` | `panel,helper` | `vps` | `vps`: the Lab (db, lab-sync, research, analyzer; also in the `lab` profile), the Trader, the harvester and the lab-api; `panel`: the panel; `helper`: the PC helper. The PC runs no Lab of its own (`lab` adds one, for development only) |
| `HELPER_CORES` | empty (= a quarter of the PC's cores, 2 of 8) | - | the PC helper's workers while the owner is at the PC (`light`); away: all but one; Full power: all |
| `HELPER_RAM_MB` | empty (no cap) | - | the helper container's memory cap |
| `TRADER_URL` | `http://host.docker.internal:8787` | `http://trader:8787` | where the Lab finds the Trader |
| `LAB_CORES` | empty (= `research.cores`, 6) | `4` (kept after YES moved here on 2026-10-26: YES uses ~0.03 core) | research workers at most, and the research container's CPU cap (`cpus:`) |
| `LAB_RAM_MB` | empty (no cap) | `4096` since 2026-10-26 (was 5632; YES's real peak is ~0.6 GB, so not cut to 2304-3072) (2304 alone ran out of memory) | the research container's memory, no swap on top; the tasks share it by their learned need (CORES.md → Memory) |
| `LAB_DISK_GB` | empty | `70` | data/ at most: over it no new bars are downloaded and the research status says so |
| `RAM_DB_MB`, `RAM_SYNC_MB`, `RAM_ANALYZER_MB`, `RAM_PANEL_MB`, `RAM_HARVESTER_MB` | empty (128, 512, 1536, 512, 1024) | `128`, `256`, `1536` (768 once a day shows its new peak), `256`, `1024` | the other containers' caps (the Trader 512 (owner, 2026-10-18: `scripts/trader_memory.py` says what a portfolio needs) and autoheal 64 are fixed; the Trader is guaranteed 256 MB and the db 64 MB, `mem_reservation`, so on a full machine the others give way first) |

**How the limits behave** (`src/tradelab/research/resources.py`):
- **CPU:** the research container gets at most `LAB_CORES` cores. Every Lab container has a low CPU weight
  (`cpu_shares` 128-256 against Docker's default 1024), so the web-hosting project takes the cores whenever it needs
  them and the Lab gets them back when it is idle.
- **RAM** (owner, 2026-10-11, T-116): the Lab always runs `LAB_CORES` workers, and the cores are never cut to
  save RAM. The tasks share `LAB_RAM_MB` instead: a task starts only when the memory it needs, learned from the
  peaks of earlier tasks like it, fits next to what the running tasks hold. A heavy task that doesn't fit waits
  with its room kept, and takes the room of several slots, up to all of them. The PC helper takes the heaviest
  task when it is on, but the VPS manages without it. How it works: [CORES.md → Memory](CORES.md#memory-the-tasks-share-the-ram).
  A worker that is killed for memory anyway is restarted, its task needs 1.5× more next time, and the task is
  queued again (an error after 3 deaths).
- **The memory rules** (T-162; the VPS's 8 GB are shared with the web-hosting project, so the peaks are cut, not the
  caps raised): research keeps 10% of `LAB_RAM_MB` unplanned, runs one unmeasured task at a time and stops its
  biggest task itself at 92% of the cap (CORES.md → Memory). The analyzer reads the backfill cells one version at a
  time (`analyzer/load.py backtest_groups`) and only the nightly run reads them: a BRIEF reuses its tables
  (data/analyzer/backtests.json); of the decisions it keeps only the week's signals, streamed. Each run records its
  own peak (`peak_mb` in data/analyzer/run.json), and a due run waits, at most 2 h, until the machine has that peak
  x1.3 free (MemAvailable). Check with `tradelab ops ask stats --wait` and `compose_ps` (restarts).
- **The VPS start values** (all caps together about 4.7 GB at worst, less in normal use) are a first guess: the VPS
  page (phase 3) shows the real use to tune them. If the web-hosting project needs more RAM at its peak, lower
  `LAB_RAM_MB` first.
- **Disk:** the estimate from results/DATA.md is 1,931 months and 58.4M M1 bars: about 0.7-1 GB of `.csv.gz` plus
  2.7 GB of `.npy` speed copies (rebuilt by themselves; never copied). With the Docker images (2-3 GB), the
  database and the research state, the whole project should need about 8-12 GB. Docker's logs are capped at 30 MB
  per container. Measure it on the PC with `du -sh data/* data/bars/icmarkets/*` and `docker system df`.

## Move the Lab to the VPS (phase 1)

The Trader trades a demo account, so it is simply stopped on the PC and started fresh on the VPS. Everything below
is the owner's (it needs the PC, the VPS and `.env`); nothing here reads or prints `.env`.

1. **The VPS:** a Linux VPS with Docker (`curl -fsSL https://get.docker.com | sh`), git and python3. Work as root
   in `/opt/tradelab`:

   ```
   mkdir -p /opt/tradelab && cd /opt/tradelab
   git clone https://github.com/JacekPodanowski/TradeLab.git
   cd TradeLab && git config credential.helper store && git fetch origin main   # user name + the GIT_TOKEN, once
   ```

   The host's git needs the token for the Trader's autodeploy (cron); the Lab's container uses `GIT_TOKEN` itself.
2. **Stop everything on the PC** (close any demo positions in cTrader first if you want a clean start):

   ```
   docker compose -p tradelab-trader down
   docker compose stop
   ```

   The PC's Lab must stay stopped once the VPS Lab runs: two Labs would both publish results to git. Phase 2 turns
   the PC into the helper. Also disable the two Windows tasks ("TradeLab Lab watchdog" and the Trader autodeploy),
   or they restart the PC's containers.
3. **Copy the state** from the PC (PowerShell in the repo; `tar` and `scp` come with Windows):

   ```
   tar -cf lab-data.tar --exclude=*.npy --exclude=data/trader-build --exclude=*.log data
   docker compose start db
   docker compose exec db sh -c 'pg_dump -U "$POSTGRES_USER" -Fc -f /tmp/lab.dump "$POSTGRES_DB"'
   docker compose cp db:/tmp/lab.dump lab.dump
   docker compose stop db
   scp lab-data.tar lab.dump root@<vps>:/opt/tradelab/TradeLab/
   scp -r ..\WebHarvester root@<vps>:/opt/tradelab/
   ```

   `data/` holds the bars, the backfill cells, the research and evolver state and the evidence ledger (the
   multiple-testing count: it must come along). The WebHarvester folder (the free agents' repo and state; it has no
   GitHub copy) goes next to it.
4. **`.env` goes through the VPS Manager** (Sprzety/VPS), never by hand: put the OpenCode login in it first
   (`python scripts/opencode_auth_to_env.py`: `OPENCODE_AUTH`, the harvester's only secret). The VPS Manager's tray
   then pushes `.env` by itself whenever `.env` or `.env.vps` is saved on the PC (or by hand: tray → Push env:
   tradelab, the panel's ⋯ → Push env, `vpsc push tradelab`). `.env` holds the PC's values; **`.env.vps`** (next to
   it, not in git) holds only the lines that differ on the VPS (`LAB_MODE=vps`, `TRADER_URL`, `TRADER_NODE_NAME=vps1`,
   the limits) and is laid over `.env` on every push. A line in `.env.vps` wins over the VPS Manager panel's value; to
   set a limit in the panel instead, remove its line. A fresh cTrader token pair
   ([BROKER.md → Get a new token pair](BROKER.md#get-a-new-token-pair-5-minutes)) is pasted into the PC's `.env`
   and reaches the VPS the same way.
5. **On the VPS**, unpack and start:

   ```
   cd /opt/tradelab/TradeLab && tar -xf lab-data.tar && rm lab-data.tar
   docker compose up -d db
   docker compose cp lab.dump db:/tmp/lab.dump
   docker compose exec db sh -c 'pg_restore -U "$POSTGRES_USER" -d "$POSTGRES_DB" --clean --if-exists /tmp/lab.dump'
   docker compose up -d --build
   ```

   This starts the Trader too (it is the Lab's `trader` service). `docker compose ps` should show every container
   healthy; `docker compose exec lab-sync tradelab trader status` should show the Trader online.
6. **Cron** (`crontab -e` as root) replaces the PC's Windows tasks:

   ```
   7 * * * *   cd /opt/tradelab/TradeLab && python3 scripts/trader_autodeploy.py >/dev/null 2>&1
   */5 * * * * cd /opt/tradelab/TradeLab && python3 scripts/lab_watchdog.py >/dev/null 2>&1
   * * * * *   cd /opt/tradelab/TradeLab && python3 scripts/lab_ops.py >/dev/null 2>&1
   ```

   The Lab itself pulls `main` and restarts on new code by itself (`git.pull` in control/bot.yaml), as on the PC.
7. **The panel** runs on the VPS (since 2026-10-17, [below](#the-panel-on-the-vps-owner-2026-10-17)), on the
   Tailscale address only. Nothing is published to the internet.

## The panel on the VPS (owner, 2026-10-17)

The PC has no front end: the owner often turns Docker off there. The `dashboard` service is in the `vps` profile and
runs beside the Lab (reads its files directly: with `LAB_MODE=vps` the panel never builds a lab-api client). Open
**http://vps1:7777** (MagicDNS; or http://100.x.y.z:7777) from the PC, a phone or any device on the tailnet.
- **Safety:** the port is published on the VPS's Tailscale address only (`DASHBOARD_HOST` in `.env.vps`, the same
  address as `LAB_LINK_HOST`): not on the public IP, so nothing outside the tailnet can even connect. **No password**
  (owner, 2026-10-17: Tailscale is the lock): `DASHBOARD_AUTH=none` with `DASHBOARD_TRUST_TAILNET=1`, which the
  safety net accepts only while `DASHBOARD_HOST` is a Tailscale address (100.64.0.0/10); on any other non-local
  address it still refuses to start. Anyone on the tailnet gets in, so keep the tailnet to your own devices:
  recommended in the Tailscale admin console: an ACL that lets only the owner's devices reach
  `vps1:7777`, and key expiry on every device (a lost phone drops off the tailnet by itself).
- **To bring the login back** (`DASHBOARD_AUTH=login`, drop `DASHBOARD_TRUST_TAILNET`), set a password first (on the
  VPS, in the repo folder):
  `printf '%s
' 'new-password' | docker compose exec -T dashboard tradelab dashboard set-password --username jacek --password-stdin`
  (at least 10 characters; every session is logged out).
- **HTTPS (optional, nicer on a phone):** `sudo tailscale serve --bg --https=443 http://100.x.y.z:7777`, then open
  `https://vps1.<tailnet>.ts.net` (the panel is published on the Tailscale address, not on 127.0.0.1).
- **The helper's controls** live on the VPS: the panel's Sleep, Wake, Full power and the top bar's zzz write
  `data/helper/sleep.json` / `full.json` there; every sync answer to the helper carries them (`ctl`) and the helper
  mirrors them into its own `data/helper/` (`helper.apply_ctl`), so they hold while the link is down and a phone can put
  the PC to sleep. `tradelab research sleep|full` on the PC sets the same files through the helper link
  (`/helper/control`). The helper card shows the helper as the VPS sees it (`worker.helper`). A helper that is off
  shows as off; start it on the PC when you want it: `docker compose up -d helper` (stop: `docker compose stop helper`).
- **The PC runs only `helper`** (`COMPOSE_PROFILES=helper`). The `panel` profile stays for development against the VPS
  (phase 3 below), but its Sleep / Full buttons are then overwritten by the VPS's controls at the next sync.

## The PC's panel reads the VPS (phase 3)

*(Since 2026-10-17 the panel runs on the VPS; this describes the lab-api link, which the CLI still uses.)*

The panel is **one**, on the PC (`dashboard` service, compose profile `panel`; the VPS runs none). With `LAB_VPS_HOST`
(or `LAB_URL=http://<address>:7778`) and `LAB_TOKEN` in the PC's `.env`, it takes every page's data from the VPS Lab
and sends every button there, so the Lab's files and git stay in one place:

- **The `lab-api`** (`src/tradelab/labapi.py`, the `lab-api` service in the `vps` profile, port `LAB_API_PORT`) runs the
  panel's own functions on the Lab's files and returns the answer as JSON (`labrpc.py` keeps datetimes and sets):
  `POST /v1/source/<method>` = a method of the panel's data source (status, overview, review, **decide** = the Review
  buttons, which write `control/portfolio.yaml` on the VPS ...), `POST /v1/call/<name>` = one of `dashboard/lab_pages.py`
  `CALLS` (the Research, Formations, Trader and WebHarvester pages, **Pause VPS research, windows, Run next**, the
  Trader buttons; the panel's Sleep and zzz act on the PC helper only, below). Only those names are served; `/healthz` needs no token, everything else `Authorization: Bearer
  $LAB_TOKEN`. With no `LAB_TOKEN` the service does not start. It publishes its port on `LAB_LINK_HOST` only.
- **The panel** (`dashboard/remote.py`): `LabClient` and `RemoteSource` stand in for the local source, so the pages
  and the JSON `/api` are unchanged. A VPS that does not answer shows "not reachable" on the pages (the shell and the
  top bar still load); a wrong token says so. Fixture mode (`DASHBOARD_FIXTURES=1`) never calls the VPS.
- **Full power / the PC helper** is [phase 2](#the-pc-helps-phase-2), on port `LAB_HELPER_PORT` with the same token.
- **The VPS page** is not in this panel: the VPS Manager app (Sprzety/VPS) shows every container's CPU, RAM and disk
  with history and changes the limits (the top bar's link to it was removed on 2026-10-11).

The owner's steps (once): in the PC's `.env` set `COMPOSE_PROFILES=panel` (the panel is now opt-in so the VPS runs none),
`LAB_TOKEN` (one long random string; the VPS Manager's push carries it to the VPS), `LAB_VPS_HOST` (the VPS's Tailscale
name or address); in `.env.vps` set `LAB_LINK_HOST` to the VPS's Tailscale address (100.x.y.z). Then
push `.env`, `docker compose up -d --build lab-api` on the VPS and `docker compose up -d dashboard` on the PC. Check:
`curl http://<LAB_VPS_HOST>:7778/healthz` prints `ok`, and the panel's pages show the VPS's data. Until the link is
there, leave `LAB_VPS_HOST` empty: the PC's panel reads its own (stale) files as before.

## The PC helps (phase 2)

The PC lends its cores to the VPS Lab while it is on (owner, 2026-10-10). The VPS's research coordinator stays the
one planner and the one writer; the PC's `helper` service only computes ([CORES.md → The PC
helper](CORES.md#the-pc-helper) for the scheduling):

- **The link**: the coordinator (`research` service, `LAB_MODE=vps` with a `LAB_TOKEN`) listens on port 7779 in its
  container, published on `LAB_LINK_HOST:LAB_HELPER_PORT` (`src/tradelab/research/remote.py`). The helper
  (`src/tradelab/research/helper.py`) calls it every 2 s: what it runs (renewing those leases), what ended, how many
  cores it has free; it gets new tasks back. The token is checked first, then the body is read (pickles: the private
  link only).
- **Leases**: a lease the helper stops renewing for 2 minutes (the PC slept, the link fell) puts its task back in the
  VPS's queue, and a late result is dropped. A helper restart loses its leases at once. A pause of the VPS's research
  reaches the helper: its tasks save their places, which go back to the VPS and resume there.
- **Sleep acts on the PC only** (owner, 2026-10-11): the Research page's **Sleep this PC** (1-12 h), the top bar's
  zzz (2 h) and `tradelab research sleep [--for 3h | --on | --wake]` write `data/helper/sleep.json` (until a time, or
  until woken). The helper then offers no cores and takes no task; its running tasks save their places and go back to
  the VPS (one that hasn't stopped after 40 s is given back unfinished, `returned`: requeued on the VPS, not counted
  as a death); its workers exit, so the PC is free within about a minute. The VPS keeps all its own cores busy. Sleep
  and Full power exclude each other (the newer wins). The VPS's research is paused only by the plainly labelled
  **Pause VPS research** on the Research page (with a confirm; `control/research.yaml` through the lab-api), by
  `tradelab research off --for 3h` on the VPS, or from the VPS Manager.
- **What leaves the VPS**: only backtest units (backfill cells, evolver units, research job runs), the heaviest
  first (10Y cells); formation tests, the calibrator and the bar check stay on the VPS.
- **The same code and files**: the helper runs its own clean checkout of `main` (the `helper_tree` volume, never the
  development folder). While its `src/` differs from the VPS's it takes nothing; once its tasks end it checks out the
  VPS's commit and restarts on it. Every task carries the hash of each repo file it names; a file the VPS changed
  after its last commit makes the helper refuse the task, which then runs on the VPS.
- **Bars**: from the PC's `data/bars`; a missing month comes from the VPS's cache, never from the broker.
  `tradelab bars pull` fetches every missing month of every symbol at once (optional; the helper needs no more than it asks for).
- **Levels: gentle while the owner works, nearly all of the PC while away** (owner, 2026-10-11; T-100). A container
  on Docker Desktop can't see Windows, so **`scripts/pc_load.py`** (started by `scripts/helper_up.ps1` and stopped by
  `helper_down.ps1`, in the owner's session; no logon task) writes every 2 s to `data/helper/load.json`: the PC's CPU (over ~10 s) and free RAM, the seconds since the last key
  or mouse input, whether a full-screen program is in front (a game, a full-screen video) and whether the camera or
  microphone is in use (a video call; Windows' privacy records). No program is named. The helper reads it every
  sync (2 s) and picks a level (`research/helper.py` `Governor`, the names in `MODES`):

  | Level | When | Workers |
  |---|---|---|
  | `backoff` | a full-screen program, a call, or under 4 GB RAM free (not counting the helper's own) | 0 |
  | `backoff` | other programs over 30% of the CPU (the helper's own share taken out) | 1, no new task |
  | `light` | the owner at the PC (input in the last 10 minutes) | `HELPER_CORES` (default 2 of 8) |
  | `away` | no key or mouse input for 10 minutes | all cores but one (7 of 8) |
  | `full` | Full power | all |

  A back-off lasts until 2 minutes after the last busy sample. **Coming down it doesn't wait for tasks to end:** the
  least advanced extra tasks save their places at once (a backtest stops at its next month, about a second) and go
  back to the VPS, which resumes them there; one that hasn't stopped within 20 s is killed and its lease given back
  (requeued, not a death). The idle workers then exit, so their memory is freed. A key pressed after 10 minutes away
  drops `away` to `light` within about 4 s (pc_load's 2 s + the helper's 2 s). Without a fresh load.json (`pc_load.py` not
  running) the helper can't see the owner, so it stops itself and logs how to start it (owner, 2026-10-26).
- **Priority**: the helper's workers run at Linux's lowest priority (`SCHED_IDLE`) under `nice 19`, the container
  has the lowest CPU weight (`cpu_shares: 2`) and is the first the VM's kernel kills when memory runs out
  (`oom_score_adj: 800`; a killed worker's task goes back to the VPS). That ranks it only inside Docker's VM; against
  Windows programs the levels above do the work.
- **Docker's memory on Windows** (`vmmem` / `VmmemWSL` in Task Executor): the WSL 2 VM keeps memory its programs
  once used, so after a night `away` it can hold gigabytes the helper already freed, and the back-off then sees too
  little free RAM. Cap it and let the VM give memory back, in `C:\Users\<you>\.wslconfig`:

  ```
  [wsl2]
  memory=6GB

  [experimental]
  autoMemoryReclaim=gradual
  ```

  then `wsl --shutdown` (Docker Desktop restarts its VM). With no `.wslconfig` the VM may take half the RAM (8 of
  16 GB). 6 GB fits the panel and about 6 helper workers; the owner's programs keep the other 10 GB.
- **Full power**: the Research page's Full power buttons (1, 3, 6, 12 h) or `tradelab research full --for 3h`
  (`--off` ends it): all the PC's cores, the back-off ignored. It is the PC's own setting (`data/helper/full.json`),
  never sent through the lab-api.
- **One work line for both machines**: the top bar and the Cores card show e.g. "VPS 4/4 · PC 6/8": the VPS's own
  cores in use, then the helper's running tasks of its cores; its state (working, backed off, full power, asleep)
  is the tooltip, and "PC (off: …)" shows only when it has no cores. From `data/helper/state.json`
  (`dashboard/helper_panel.py` `work_line`; the modes are `research/helper.py` `MODES`). The Cores card's PC columns
  follow the same count: the VPS keeps a PC task on its core until its lease ends, so a PC column shows a task only
  while the helper here runs it (`dashboard/lab_pages.py` `pc_columns`). The Research page's PC helper line shows the
  level, cores, running tasks, the others' CPU and free RAM, without the back-off reason and without the live glow.
- **Time estimates**: each lane learns its seconds per year of data on each machine (`rates`, `rates_pc` in the
  research status). The Cores card's headline, `results/LAB.md` (research queue) and `results/SINCE.md` say
  "all done: X with the PC, Y VPS only"; each task's tooltip shows its VPS and PC time; the PC's cores show as
  "PC 1", "PC 2" … on the Cores card. Shown only: nothing caps the queue.

**The owner's steps** (once, after phase 3's link works):
1. In the PC's `.env` set `COMPOSE_PROFILES=helper` (the panel is on the VPS now; `LAB_TOKEN` and `LAB_VPS_HOST` are there already; use the
   VPS's Tailscale address 100.x.y.z if the container can't resolve the name). Push `.env`; the VPS needs nothing new.
2. On the VPS: `docker compose up -d research` (it publishes the helper port on `LAB_LINK_HOST`).
3. On the PC, start the helper with its load sampler by hand: `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\helper_up.ps1`
   (stop it with `scripts\helper_down.ps1`). Nothing starts them at logon, and the helper has `restart: no`.
4. Check: `docker compose logs --tail 20 helper` names the VPS and shows no link error;
   `docker compose exec helper tradelab research full` prints the helper's mode and "link ok"; the panel's Cores card
   shows PC cores while research runs.

## At rest (T-99, T-101)

Owner, 2026-10-11: a container with nothing to do uses as little as it can, without slowing its real work. What was
done: the research coordinator **ends its worker processes after 2 minutes with an empty queue** (`IDLE_EXIT_S` in
`research/scheduler.py`) and starts them again with the next task (up to one 30 s check later), then returns freed
heap pages to the OS (`idle.release_memory`); the analyzer **sleeps until its next scheduled slot** (30 s to 5 min,
`idle.idle_wait`) and trims memory after each run; the code-watch of every service reads its config only when its
60 s check is due (it read a file every 5 s); the panel's polling cards (top bar, Cores, harvester, helper) **pause in
a hidden browser tab** (`[!document.hidden]`); postgres starts with `shared_buffers=64MB` (`PG_SHARED_MB`),
`work_mem=8MB`, `max_connections=30` (apply with `docker compose up -d db`). Kept as they were: the Trader (never
slower), lab-sync's one status call a minute (the Trader's gap detection), the research speed when busy.

Measured on 2026-10-11 (12 samples of `docker stats --no-stream`, 30 s apart, before the changes; the VPS researching,
the PC helper busy):

| Service | VPS CPU % | VPS memory MiB | PC CPU % | PC memory MiB | VPS CPU % after | VPS memory MiB after | PC CPU % after | PC memory MiB after |
|---|---|---|---|---|---|---|---|---|
| research | 28 (busy) | 125-533 | | | 0.02 (median; one sample 16.9) | 126 (126-132) | | |
| trader | 0.5 | 62 | | | 0.35 (0.27-2.0) | 60 (59-61) | | |
| lab-api | 0.35 | 79 | | | 0.29 (0.24-2.4) | 80 (79-84) | | |
| db | 0.01 | 34 | | | 0.00 (one sample 7.0) | 17 (17-17.4) | | |
| lab-sync | 0.00 | 79 | | | 0.00 (one sample 26.9) | 86 (64-86) | | |
| analyzer | 0.00 | 47 | | | 0.00 | 47 | | |
| harvester | 0.01 | 11 | | | 0.00 | 11 | | |
| autoheal | 0.6 | 6 | 9 (Windows' stats call adds to it) | 6 | 0.00 (one sample 12.6) | 6.5 | 0-11 (median 0) | 6 |
| dashboard | | | 4 (a page open: polling) | 71-81 | | | 0.18 (median; 11 of 12 samples 0.15-0.25, one 60.85) | 67-69 |
| helper | | | 160 (busy) | 3,750 | | | busy: leases VPS tasks (0-277) | 541-2,017 |

Every VPS service except research was already under 1% CPU at rest; the saving is research's idle pool and the
polling that stops with a hidden tab. The PC "after" column: 12 samples 30 s apart, 2026-10-11 14:16-14:27 UTC, taken
5 min after the start (the panel's state in the browser was not checked, so the dashboard's one 60.85% sample may be
a page poll). The PC helper was busy throughout (it takes VPS leases), so its numbers say nothing about rest. The
VPS "after" columns were measured on 2026-10-11, 19:11-19:18 UTC (T-105): `docker compose up -d db` on the VPS (the db
was recreated at 19:11 UTC with the new settings: healthy, no restart, no connection error in the analyzer's or lab-sync's
logs), then research paused by hand with `tradelab research off --for 7m` (the 12 samples, 30 s apart, 19:11:53-19:17:49
UTC, all inside the pause). The db's memory is 17 MiB (34 before); research's idle pool ends, so it sits at 126 MiB
(busy: 125-533). Backfill cell time: not measurable, the published results carry no cell times.

## Checks from the cloud (phase 4)

A cloud agent needs no PC to look at the VPS. It writes **`control/ops/<id>.yaml`** to `main` (flat `key: value` lines,
`src/tradelab/ops.py`), the VPS Lab runs it **once per file content** (edit the file to run it again), and the answer
is in **`results/ops/<id>.md`** within about 2-3 minutes (the fast loop below). Never
arbitrary shell: the kinds are fixed, every argument is validated, no command goes through a shell, and a file that
breaks a rule gets a `refused` answer saying why.

| `kind` | Arguments | Runs |
|---|---|---|
| `pytest` | `path: tests/unit/test_x.py` (a file, folder or `file::test` under `tests/`) | `pytest -q <path>` in the research container (waits while research is asleep; 30 min at most) |
| `research_status` | none | `tradelab research status` |
| `trader_status` | none | `tradelab trader status` |
| `du` | none | `du -sh data/*` |
| `logs` | `service: research`, `lines: 50` (1-500; the services of docker-compose.yml) | `docker compose logs --tail <lines> <service>` |
| `compose_ps` | none | `docker compose ps -a` |
| `stats` | none | `docker stats --no-stream`: CPU, memory, PIDs per container |
| `restart` | `service: analyzer` (analyzer, autoheal, db, harvester, lab-api, lab-sync, research, trader) | `docker compose restart <service>`, at most once an hour per service (`data/ops/restarts.json`); `trader` only while lab-sync's fresh status shows it flat (no position, no order), else refused |
| `research_sleep` | `for: 2h` (1 min to 24 h), `reason: …` | the VPS's own research pause in `control/research.yaml`, committed with the reason and the ops id |
| `research_wake` | `reason: …` (optional) | ends it: research follows its schedule again |
| `git_status` | none | the VPS checkout: branch, ahead / behind `origin/main` (as of the last fetch), the last fetch, the newest commits, changed tracked files, lock files and their age (a lock over 5 min = problem) |
| `broker_symbols` | none | the symbol names the broker offers (count + names), asked of the Trader's `/symbols` with the token the Lab holds; never a token or account |
| `spreads_on` · `spreads_off` | none | the spread logger's switch on the Trader (`POST /quotes`, saved there, no restart): `tradelab ops ask spreads_on --wait` is `tradelab spreads on` from anywhere |
| `env_keys` | none | the key names in `.env` and `.env.vps`, each `set` or `empty`: never a value |
| `bundle` | none | the Lab's settings bundle hash against the one the Trader applied (and any pending) |
| `auth_status` | none | one line per outside login, `works` / `NOT working` / `unknown` and when it runs out, never a value, a length or a first character: the Trader's broker connection (lab-sync's status and the cTrader key's expiry), OpenCode for the harvester (`OPENCODE_AUTH` set, no login failure in its last 300 log lines, its last finished topic), the git push key (one read-only GitHub call: accepted, push access, the expiry GitHub reports), Tailscale (`tailscale status`: running, node-key expiry) |
| `deployed` | `commit: 1a2b3c4` (a commit hash on `main`) | does every Lab service (lab-sync, research, analyzer, lab-api) and the Trader run that commit or newer: a service counts when the last change to its code at that commit (src/, pyproject.toml; the Trader's: also config/, Dockerfile) is in the commit it runs (`data/lab/code/<service>.json`; the Trader's image label), so a docs-only commit is deployed at once. The answer waits up to 15 minutes for a Lab service still pulling or restarting; then OK, or `behind` with each late service and why: the checkout hasn't pulled it, it is restarting, it needs a `rebuild` (pyproject.toml changed), it runs the known-good code (a rollback), the Trader waits for its next autodeploy slot (and the autodeploy's last log line). The Trader never holds the answer |
| `rebuild` | `service: research` (research, analyzer, lab-sync, lab-api, harvester) | `docker compose up -d --build <service>` when the service's image was built before the last commit to `Dockerfile`, `pyproject.toml` or `requirements.txt`; otherwise refused with "nothing to rebuild" and the two times. At most once an hour per service (`data/ops/rebuilds.json`); `trader` and `db` are refused ("ask the owner"). The answer has the build's last 30 lines and the service's state after |

Every night after 03:00 UTC the `research` service also runs the whole suite (`pytest -q -n 2`, 30 min at most, only while research is awake) and writes `results/TESTS.md` (counts, each red test with its last commit and author); `tradelab doctor` fails on a red test or a report older than 36 h (research/nightly_tests.py).

The container kinds (pytest, research_status, trader_status, du, research_sleep, research_wake, bundle) run in the
`research` service (a thread of its own); the host kinds (logs, compose_ps, stats, restart, git_status, env_keys, auth_status, harvester_ping, rebuild, deployed)
need Docker, git or the host's `.env`, so cron runs them: add `* * * * * cd /opt/tradelab/TradeLab && python3
scripts/lab_ops.py >/dev/null 2>&1` to the VPS crontab (move, step 6; every minute since T-109, a lock keeps runs from overlapping). Only `LAB_MODE=vps` runs ops files. An answer
keeps the last 300 lines, hides values after words like token, secret, password, and hides the account number and
money amounts (account, login, equity, balance, margin, profit: CLAUDE.md → Never).

**`results/ERRORS.md`** (T-110): every error and traceback of every service over the last 24 h from `docker compose logs`,
grouped by their text with times, numbers, ids and paths stripped (service, count, first and last seen, one example: a
traceback's last 15 lines), newest last seen first, at most 30 groups, "none in 24h" when clean. `scripts/lab_ops.py`
(cron, every minute, with a lock so a long `rebuild` is not started twice) rewrites it when older than 10 minutes and
the Lab publishes it with `results/`. Masked before grouping: the values of the keys in `.env` / `.env.vps` (compared in
memory, never written), `token=` / `password:` style values, bearer strings and token-looking strings
(`src/tradelab/errorlog.py`).

**The fast loop** (T-109, `gitsync.fast`): every minute lab-sync fetches `main`; when everything new there is under
`control/` or `results/` (an ops file, a job, a setting, `ops clean`) it brings it in at once, and a new answer in
`results/ops/` (or `results/ROLLBACK.md`) is committed as `lab: ops <ids>` and pushed at once. New code still waits for
the normal 5-minute pull; meanwhile an answer goes up aside (a temporary worktree, the checkout untouched). So an
answer takes: up to a minute to arrive, up to a minute for cron (or the research service) to run it, up to a minute to
publish: 2-3 minutes. `git.fast_every_s` in control/bot.yaml (0 = off).

### One look at the VPS: results/VPS.md and `tradelab doctor`

**`results/VPS.md`** (T-108): `scripts/lab_ops.py` (cron, every minute) rewrites it when older than 10 minutes, right
after ERRORS.md, and lab-sync publishes it with `results/`, so a routine sees the VPS without an ops file
(`src/tradelab/vpsinfo.py`). It holds every container of the compose project (state, health, uptime, restarts, CPU %,
memory against its `mem_limit`: `docker compose ps`, `docker inspect`, `docker stats`), data/ against `LAB_DISK_GB` (the
research worker's hourly measure) and the disk, the checkout (branch, commit, behind `origin/main` as of the last fetch,
the last fetch, when HEAD last moved, lock files and the stale ones), the code each service runs (the workers' own
records in data/lab/code/, as LAB.md, and the Trader image's `tradelab.commit` label), the cron jobs' last run, exit
code and duration (each of lab_ops, lab_watchdog and trader_autodeploy writes `data/lab/cron/<name>.json` at its end),
the active Trader (mode, online, positions and orders counted, broker connected, its bundle against the Lab's: lab-sync
records `lab_bundle` in data/lab/traders.json at every push), research ON / asleep with its queue, and each service's
newest error group from results/ERRORS.md (read, never collected twice). Every value is masked like ERRORS.md before it
is written; no account number or money. The same facts close the file as one JSON block for the doctor.

**`tradelab doctor [--since 8h]`** fetches `main` and reads `results/` on `origin/main` (`git show`: a branch or an old
checkout still sees the newest files; `--no-fetch`, or `--local` for the working tree) and prints KEEPER.md Task 1's
list as PASS / FAIL lines: the newest `lab:` commit under 1 h; LAB.md, BRIEF.md (5 h) and HEALTH.md (25 h) on time and
every Lab worker on main's code with no git error (the PC's dashboard doesn't count); no Trader GAP or RESTART over 30
min in trading hours, no new Trader error and `stale: none` (HEALTH.md, since `--since`, default 24 h); VPS.md under 40
min old, every container running and none unhealthy or crash-looping (3+ restarts, up under an hour), none at 95% of
its memory, data/ under 80% of `LAB_DISK_GB` and the disk under 90%, the checkout on main without stale locks or an old
fetch, the cron jobs on time (lab_ops 10 min, lab_watchdog 15 min, trader_autodeploy 2 h) with exit 0, the Trader
reporting within 10 min with the Lab's bundle; ERRORS.md under 40 min old with no group seen 10+ times and once in
the last hour; the harvester not stuck over 2 h and fewer than 2 failed topics; no ops answer since `--since` that
failed (refused is an answer). Each fail names the `ops ask` kind to look closer with. Exit 0 all pass, 2 a fail
(`src/tradelab/doctor.py`).

**Asking from anywhere:** `tradelab ops ask <kind> [key=value ...] [--note "…"] --wait` validates the request with
these same rules, writes `control/ops/<kind>-<time>.yaml`, commits only that file, pushes it to `main` and, with
`--wait`, fetches `main` every 20 seconds until `results/ops/<id>.md` answers this content (25 minutes at most), then
prints it (exit 0 OK, 2 a problem or refused, 3 no answer yet: `tradelab ops show <id>` later). `tradelab ops clean`
deletes the answered requests and their answers in one commit (`src/tradelab/opsask.py`; how the routines use it:
CLAUDE.md → Managing the VPS). **`results/HEALTH.md`** gains a `## LAB` block: the disk (data/ against `LAB_DISK_GB`),
the workers and their limits, and each container's state and restart count (`scripts/lab_watchdog.py` writes
`data/lab/containers.json` every 5 minutes). Example: `control/ops/gitsync-tests.yaml` with `kind: pytest` and
`path: tests/unit/test_gitsync.py`.

## A way back from bad code (T-109)

New code reaches the Lab by `main` alone, so a bad push could stop it until someone fixes main. The VPS's watchdog
(`scripts/lab_watchdog.py`, cron every 5 minutes, outside the containers: a broken lab-sync can't stop it;
`src/tradelab/rollback.py`) takes a sample of the Lab services each run (state, restart count, health) and:
- **remembers the known good:** the code commit (the last change to src/ or pyproject.toml) every Lab service ran for
  15 minutes without a crash (`data/lab/rollback.json`);
- **rolls back** when, on new code, a Lab service (lab-sync, research, analyzer, lab-api) restarts or exits with an
  error 3 times within 10 minutes, or fails its healthcheck twice in a row: that commit's `src/` is unpacked into
  `data/lab/pin/<sha>/src` (`git archive`; git history and the checkout are never touched), `data/lab/pin/active`
  names it, and the Lab services are recreated. Their entrypoint (`x-lab-entry` in docker-compose.yml, inline so bad
  code can't break it) puts the pinned `src/` first on `PYTHONPATH` and sets `TRADELAB_CODE_PIN`; they record it
  (`data/lab/code/`, results/LAB.md: "pinned") and don't restart for new code. **`results/ROLLBACK.md`** (published
  within a minute) says the bad commit, the service, why and its last 30 log lines (secrets masked);
- **tries again** once main's code moves past the bad commit: the pin is removed and the services restart on main (a
  new crash loop rolls back again). Crashing on the known-good code too means it isn't the code: the pin is removed
  and that commit is not rolled back again.
Never the Trader (its image and bundle have their own checks), never db or the harvester; no known-good commit yet
means nothing to go back to. `ops ask deployed` names a pinned service as behind, with the reason.

## The emergency Trader on the PC (manual only)

There is no automatic failover: Docker restarts a crashed Trader on the VPS by itself, and autoheal restarts an
unhealthy one. If the VPS is down for long and a Trader must run, do it by hand:
1. Make sure the VPS Trader is stopped (`docker compose stop trader` on the VPS, if it is reachable). One token pair
   can't be held by two Traders.
2. On the PC: paste a fresh token pair into `.env`, set `TRADER_URL=http://trader:8787`, and start the Trader with
   the Lab's link to it, which sends it the strategies (`docker compose up -d db lab-sync trader`).
3. Going back: stop the PC Trader and lab-sync, paste a fresh pair into the VPS `.env` and start its Trader again.
