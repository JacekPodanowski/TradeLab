# TradeLab v2: one routine, light, slow and steady

L2 plan to rebuild TradeLab on the PC as a much simpler, lighter app run by one Opus routine a day, then put it back on
vps1 as the new version.

==================================================

**Status:** Brainstorm · **Priority:** Low · **Model:** Opus
Part of: __PROJECT_STAR__.md (UP NEXT: TradeLab v2) · Touches: the whole repo, `control/agents.yaml`, the routines, vps1 ·
Linked: `RealSites/TODO/Now/SHIP2.md` (Stage T took TradeLab off vps1)


## 1 · Goal
TradeLab grew too complicated: four routines a day, ~30 GB of data on vps1 and ~2 GB of RAM, while nobody read its
results for weeks. Jacek: "I want to simplify the TradeLab. So it will work on one Opus routine a day. We have to remove
all of the other routines and just automate their jobs"; "I don't think it needs so much resources like it has now. I
think it became too complicated."

**Success:** one Opus routine a day, the night research finished before it starts, the Lab idle and small during the
day, and the app slowly improving in the background.
**Anti-goals:** a second team of routines; research running all day; data kept "just in case"; uploading the old code
back unchanged.


## 2 · Today
- **Offline since 2026-12-12** (RealSites `TODO/Now/SHIP2.md` Stage T): every container, cron line and the `vpsd` entry
  removed from vps1; the four routines (Keeper, Inventor, Executor, Developer) disabled, not deleted. The data that existed
  only on vps1 is in `backups/vps_2026-12-12/` on the PC (a `tradelab-db` dump, `data/` files, `INVENTORY.txt` of what
  was not downloaded); `results/`, `knowledge/`, `strategies/` and `research/` are in this repo.
- Before: 9 containers (research 1.1 GB RAM, analyzer, lab-sync, lab-api, dashboard, trader, harvester, db, autoheal), the
  harvester and research holding 15.5 GB inside their containers, the Trader on a demo account.


## 3 · Decisions
- **One Opus routine, every morning at about 06:00 UTC** (Jacek: "I want this routine to run maybe each morning around
  6 AM"). It reads the night's results and decides; the jobs of the Keeper, Executor and Developer become Python jobs or
  this routine's work.
- **Research only from midnight to 06:00 UTC, light the rest of the day** (Jacek: "TradeLab should do the research after
  the midnight ... and otherwise it should stay lightweight. Because the results are needed by the routine, and he will
  look at them in the morning, so he doesn't have to research it during the day").
- **Slow, steady development** (Jacek: "I want this app to always slowly develop in the background. By this one Opus
  routine, but much slower than it was before").
- **Less data:** keep only the symbols really used (Jacek: "choose the ones that we are really using"; a cap of about
  20 GB was floated, not decided), chosen from the reviewed local copy.
- **Cleaned up on the PC before it goes back** (Jacek: "we have to locally clean up all of the unneeded functions from this
  app before uploading it again to the VPS"): unused services, jobs and tools removed, not carried over.
- **No GitHub Actions, no paid services** (TradeLab's standing rule).


## 5 · Open Questions
Asked when this plan moves to `TODO/Now/`, not before:
1. Which symbols stay? Recommendation: the ones with a strategy trading or in testing in the last 60 days, plus what
   their filters read.
2. Does the Trader keep running 24/7 on the demo account in v2, or only once a strategy passes the gate?
   Recommendation: only then.
3. Which services survive (research, analyzer, harvester, dashboard, lab-api, lab-sync)? Recommendation: one Lab
   container for the night research and one small Trader; the dashboard as a static page from `results/`.
4. Keep the PC helper (lending cores) or drop it? Recommendation: drop it; the night window is enough.


## 6 · Stages
- [ ] **Stage 1 · Review the saved data (Opus, ~45m):** go through `backups/vps_2026-12-12/` and `INVENTORY.txt` with
  Jacek; pick the symbols and data to keep. Verify: a keep-list with sizes in §3.
- [ ] **Stage 2 · Cut the app (Opus, ~2h):** remove unused services, jobs, CLI commands and docs; fold the routines'
  jobs into Python jobs and one `ROUTINE.md`. Verify: the full test suite passes on the PC; `docker compose config`
  lists only the kept services.
- [ ] **Stage 3 · Night schedule (Sonnet, ~45m):** research runs only 00:00-06:00 UTC and idles otherwise; memory caps
  measured. Verify: one night run on the PC finishes by 06:00 and the Lab idles under its cap during the day.
- [ ] **Stage 4 · Back on vps1 (Sonnet, ~45m, loads `vps-ops`):** deploy v2, its `vpsd` entry, the one routine at
  06:00 UTC. Verify: three mornings in a row the routine reads a finished night's results; vps1's RS worker and
  realsites.pl unaffected (`rs check`).


## 7 · Done When
- One routine a day at ~06:00 UTC, the others gone.
- TradeLab on vps1 fits a small, measured share of its RAM and disk, and research runs only at night.
- The app still moves: the routine's history shows steady small steps.
