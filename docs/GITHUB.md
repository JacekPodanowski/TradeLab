# GitHub: the Lab's link to the repo

The Lab publishes what it writes (reports, formation verdicts, evolver versions, partner messages) to the private GitHub repo, and pulls `main` back: the AI's decisions ([AI_TEAM.md](AI_TEAM.md#how-the-ai-connects-to-the-lab)) and a cloud session's code, which the Lab's workers then run by themselves (§5). The Trader never talks to git.

The repo is `JacekPodanowski/TradeLab` (**private**), and the Lab uses it as `origin`. Git on the PC already has your credentials, so `git push` works for you. The Lab's **container** has none, so it needs a token.

**Status (2026-10-01):** the token is in `.env` and works (fetch and a dry-run push from `lab-sync`); `publish` / `pull` are on, on the VPS Lab only (the PC's Lab, `LAB_MODE=local`, never commits). It expires after 90 days: renew it with step 1.

## 1. Make a token (5 minutes)

1. GitHub → your picture → **Settings** → **Developer settings** → **Personal access tokens** → **Fine-grained tokens** → **Generate new token**.
2. **Name:** `tradelab-lab`. **Expiration:** 90 days (GitHub emails you before it expires).
3. **Repository access:** **Only select repositories** → `TradeLab`.
4. **Permissions** → **Repository permissions** → **Contents: Read and write**. Leave everything else at *No access*; *Metadata: Read* is added automatically.
5. **Generate token**, copy it (it's shown once), and paste it into `.env`:
   ```
   GIT_TOKEN=github_pat_...
   ```
   Leave `GIT_REMOTE` empty to use `origin`.
6. Restart the Lab so it reads the new `.env`: `docker compose up -d`.

The token only reaches git as an HTTP header, for one command at a time. It is never written to `.git/config`, a remote URL or a log.

## 2. Check, then switch it on

```bash
docker compose exec lab-sync tradelab git status --fetch     # token: true, ahead / behind
docker compose exec lab-sync tradelab git publish --no-push  # commit the publish paths only, don't push yet
```

When that looks right, switch it on in [control/bot.yaml](../control/bot.yaml):

```yaml
git:
  publish: true      # commit + push the publish paths when they changed, at most hourly
  pull: true         # bring main in every 5 minutes
```

## 3. Rules

- **Publish commits only `git.publish_paths`**: what the Lab writes, `results/` (with `results/LAB.md`, `EVOLVER.md` and `BACKFILL.md`, §5), `Z_Communication/`, `formations/` (the Formationer's verdicts), `strategies/` (the evolver's versions), `control/portfolio.yaml` (its lines for adjusted families), `research/inbox/` (the free agents' results) and `knowledge/` (the tests' result lines, docs/CORES.md). **`strategies/_inbox/` is never published** (received files wait for your review). Work in progress elsewhere in the repo is never committed by the Lab. A commit is named after what it holds (`lab: results 12, formations 1 (… UTC)`). A push also sends any local commits already on `main`: commit your own work normally.
- **Only on `main`** (or `GIT_BRANCH`). While another branch is checked out, publish and pull do nothing and report it once, so a feature branch is never pushed to `main`.
- **Main is brought in, never merged over.** Pull (every 5 min) and publish (before its push) fetch `main`: no local commits → a fast-forward; local commits (the Lab's, the panel's, yours) → they are replayed on top of `main` (a rebase; they were never pushed, so nobody else has them). A local change to a file `main` also changed is committed first when it is under the publish paths, refused otherwise. **Refused doesn't stop publishing** (2026-10-06): when an uncommitted edit outside the publish paths (an agent session at work in this checkout) blocks the pull, the Lab still pushes its own commits, replayed onto `main` in a temporary worktree inside `.git` (`gitsync.push_aside`); nobody's working files are touched, commits that aren't the Lab's stay local, and once the edit is committed the next rebase drops what `main` already has. `results/LAB.md` keeps showing the blocked pull until then, and the Lab's code updates wait for it. **A conflict changes nothing:** the rebase is aborted, a `GIT_FAILED` alert names the files (the panel's Trader page, and `results/LAB.md`'s last error). Fix it by hand (`git pull --rebase`, resolve, `git rebase --continue`), and the Lab continues by itself. Never a merge commit, never a force-push.
- **CI skips the Lab's pushes** that change only `results/`, `Z_Communication/` or `formations/` (`.github/workflows/ci.yml`); pull requests always run.
- **Commands:** `tradelab git status [--fetch]` (also the switches and the publish paths), `tradelab git publish [-m msg] [--no-push]`, `tradelab git pull`.

## 4. The Manager's routine, the gate and auto-merge (T-09)

Built 2026-10-01 (cloud session); the switches are yours:

**Since 2026-10-06 (owner):** two routines, the Manager (Sonnet, **11:00 and 23:00 UTC** since 2026-10-14, its prompt `agent/prompts/manager.md`: "follow MANAGER.md") and the Inventor (Opus, **00:00 and 12:00 UTC**, `agent/prompts/inventor.md`: "follow INVENTOR.md"); and since 2026-10-09 the Developer (Opus, **02:00 UTC**, switched on by the owner when the plan's usage is free, `agent/prompts/developer.md`: "follow DEVELOPER.md"); and since 2026-10-11 the Keeper (Haiku, **22:00 and 10:00 UTC**, `agent/prompts/keeper.md`: "follow KEEPER.md"); and since 2026-10-12 the Researcher (Opus, **04:00 UTC**, 06:00 Polish time, `agent/prompts/researcher.md`: "follow RESEARCHER.md"); each **commits and pushes straight to `main`** (no pull request, no label). So step 1 is that schedule instead of the daily one with an API trigger, steps 2 and 4 are only needed if the gate is switched on again, and in step 3 the Claude GitHub App must be on the bypass list. The gate and auto-merge below stay built but unused.


- **`.github/workflows/brain-gate.yml`** (the gate): on every push of `results/BRIEF.md` or a partner message to `main`, `scripts/brain_gate.py` decides in Python whether to wake the Manager: `NEEDS_ACTION yes` (once per BRIEF), a new `NEW-TB-<n>.md`, an empty research queue (once a day), at most `max_runs_per_day − 1` wakes a UTC day from [control/agents.yaml](../control/agents.yaml) (one run stays for the deep review). Its state lives in the workflow's cache.
- **`.github/workflows/ci.yml`**: `tradelab validate` and `pytest -q` on every pull request and push to `main` (read-only).
- **`.github/workflows/auto-merge.yml`**: a pull request labelled `manager` whose every path is the Manager's own (`scripts/automerge_check.py`, read from `main`, never from the PR) gets GitHub's auto-merge, so it merges when `ci / tests` passes. Anything else waits for you.
- **`agent/prompts/manager.md`**: the routine's prompt.

**Your steps, once:**
1. claude.ai → Code → **Routines** → new routine on this repository: the prompt from `agent/prompts/manager.md`, Opus, effort medium, a schedule (its times: control/agents.yaml), and an **API trigger**. Copy the trigger's URL and token.
2. GitHub → the repo → **Settings → Secrets and variables → Actions**: `MANAGER_ROUTINE_URL` and `MANAGER_ROUTINE_TOKEN`. Without them the gate only writes what it would have done (a warning in the run).
3. **Settings → General → Pull Requests:** allow auto-merge. **Settings → Rules → Rulesets** → new branch ruleset on `main`: require the status check `ci / tests` (so no pull request merges red), and add **Repository admin** (your token, which the Lab pushes with) and the **Claude** GitHub App (cloud sessions merge their finished work, CLAUDE.md rule 9) to the **bypass list**, so their direct pushes to `main` aren't refused. Don't turn on "Restrict pushes" without that list.
4. **Issues → Labels:** create `manager`.
5. Then switch publishing on (§2): on the VPS Lab only.

## 5. Cloud sessions and the Lab

A cloud session (claude.ai/code) has no `.env`, no `data/` and no Docker; the Lab has all three. They talk through `main`:

- **Cloud → Lab:** the cloud session pushes its finished work straight to `main`, a fast-forward (CLAUDE.md, rule 9). Within `pull_every_min` the Lab pulls it; a session on the PC needn't wait: `tradelab vps pull` asks the VPS's lab-sync through the lab-api to pull at once (`gitsync.ask_pull`, data/lab/pull_ask.json → pull_answer.json). **New code runs by itself:** lab-sync, research, analyzer and the dashboard each notice a new `src/` (the dashboard within a minute) and exit; Docker (`restart: unless-stopped`) starts them again on the new code (the Lab's image installs the mounted repo in editable mode; every research task saves its place first, docs/CORES.md). A changed `pyproject.toml` needs `docker compose up -d --build`: the workers keep their code and lab-sync raises `LAB_REBUILD` once. **Did it arrive?** `tradelab ops ask deployed commit=<sha> --wait` answers once every Lab service (and the Trader) runs it, or names who is behind and why. **Bad code is undone:** a Lab service crash-looping on new code puts the Lab on the last known-good commit until main moves on (`results/ROLLBACK.md`; [VPS.md → A way back from bad code](VPS.md#a-way-back-from-bad-code-t-109)). The **Trader** doesn't reload: it rebuilds itself after the Manager's runs (docs/DOCKER.md). Off with `git.reload_code: false` in `control/bot.yaml`.
- **Research questions** go as a job file, `control/jobs/<id>.yaml` ([RESEARCH.md](RESEARCH.md)): the research worker runs it, and its answer comes back in `results/jobs/<id>.md`.
- **Checks on the VPS Lab** (a test in the Lab's container, `research status`, `trader status`, a container's last log lines, the size of `data/`, `docker compose ps`) are ops files: write `control/ops/<id>.yaml` (kinds and arguments: [VPS.md → Checks from the cloud](VPS.md#checks-from-the-cloud-phase-4)), push it to `main`, and read `results/ops/<id>.md` 2-3 minutes later (`tradelab ops ask <kind> --wait` does all of it; edit the file to ask again). The VPS fetches `main` every minute and brings in at once whatever touches only `control/` or `results/` (new code waits for the normal pull), and publishes an answer at once (`gitsync.fast`). `results/HEALTH.md` also carries the disk, the workers and the containers' restarts. Never arbitrary shell. A project managed only from the cloud needs nothing else.
- **Steps ops files cannot do** (a real run of a new tool, a rebuild, anything needing the owner) are small tasks in a TODO.md **Haiku** slot marked **PC only.**, run by a session on the owner's PC (`ssh vps1`); every other Haiku task is the Keeper's (KEEPER.md).
- **Lab → cloud:** everything the Lab writes reaches `main` within `publish_every_min`: the brief and reports, formation verdicts, evolver versions, partner messages, and **`results/LAB.md`**: the commit of main's last `src/` change, the code commit each worker runs (older = it restarts soon; a Lab publish or a config change moves neither, so LAB.md changes only with new code, a setting or an error), the git switches, the research worker's backtests side by side, and the last git error. A cloud session reads it to know whether its merge has arrived and runs.
- **What the Lab's data says, without `data/`** (T-43): `data/` never leaves the VPS (it holds the account login), so the Lab writes the aggregates a cloud task needs into `results/`: **`BACKFILL.md`** (the grid, and after a cost model change the old mean R per trade and N beside the current ones, and the 5Y/10Y tracks the new 3Y result re-gated) , **`EVOLVER.md`** (the research worker, after each evolver step: per family the last search with its hours, backtests, `from_cells`, outcome and why; the search in progress; the last 30 events; the out-of-sample folds and the first candidates of the latest search; whether the evolver waits) and **`data/invert.csv`** (every version the invert screen judged, with its numbers), and **`DATA.md`** (weekly: suspect bars in the M1 cache). Only R, counts and verdicts: no trades, no account data. A cloud task that needs more asks for a new summary here rather than for `data/`.

