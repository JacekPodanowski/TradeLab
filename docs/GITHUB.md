# GitHub: the Lab's link to the repo

The Lab publishes `results/` to the private GitHub repo and pulls `control/` changes back (the AI's decisions, [AI_TEAM.md](AI_TEAM.md#how-the-ai-connects-to-the-lab)). The Trader never talks to git.

The repo is `JacekPodanowski/TradeLab` (**private**), and the Lab uses it as `origin`. Git on the PC already has your credentials, so `git push` works for you. The Lab's **container** has none, so it needs a token.

**Status (2026-09-30):** the token is in `.env` and works (fetch and a dry-run push from `lab-sync`); `publish` / `pull` are still off until T-09 switches them on. It expires after 90 days: renew it with step 1.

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
docker compose exec lab-sync tradelab git publish --no-push  # commit results/ only, don't push yet
```

When that looks right, switch it on in [control/bot.yaml](../control/bot.yaml):

```yaml
git:
  publish: true      # commit + push results/ when it changed, at most hourly
  pull: true         # git pull --ff-only every 5 minutes
```

## 3. Rules

- **Publish commits only `results/`**, so work in progress elsewhere in the repo is never committed by the Lab. A push also sends any local commits already on `main`: commit your own work normally.
- **Only on `main`** (or `GIT_BRANCH`). While another branch is checked out, publish and pull do nothing and report it once, so a feature branch is never pushed to `main`.
- **Pull only fast-forwards.** If your branch and GitHub have both moved on, the Lab changes nothing and raises a `GIT_FAILED` alert on the panel's Trader page. Fix it by hand (`git pull --rebase`), and it continues by itself.
- **Commands:** `tradelab git status [--fetch]`, `tradelab git publish [-m msg] [--no-push]`, `tradelab git pull`.

## 4. The Manager's routine, the gate and auto-merge (T-09)

Built 2026-10-01 (cloud session); the switches are yours:

- **`.github/workflows/brain-gate.yml`** (the gate): on every push of `results/BRIEF.md` or a partner message to `main`, `scripts/brain_gate.py` decides in Python whether to wake the Manager: `NEEDS_ACTION yes` (once per BRIEF), a new `NEW-TB-M<n>.md`, an empty research queue (once a day), at most `max_runs_per_day − 1` wakes a UTC day from [control/agents.yaml](../control/agents.yaml) (one run stays for the deep review). Its state lives in the workflow's cache.
- **`.github/workflows/ci.yml`**: `tradelab validate` and `pytest -q` on every pull request and push to `main` (read-only).
- **`.github/workflows/auto-merge.yml`**: a pull request labelled `manager` whose every path is the Manager's own (`scripts/automerge_check.py`, read from `main`, never from the PR) gets GitHub's auto-merge, so it merges when `ci / tests` passes. Anything else waits for you.
- **`agent/prompts/manager.md`**: the routine's prompt.

**Your steps, once:**
1. claude.ai → Code → **Routines** → new routine on this repository: the prompt from `agent/prompts/manager.md`, Opus, effort high, a schedule at **00:07 UTC** daily, and an **API trigger**. Copy the trigger's URL and token.
2. GitHub → the repo → **Settings → Secrets and variables → Actions**: `MANAGER_ROUTINE_URL` and `MANAGER_ROUTINE_TOKEN`. Without them the gate only writes what it would have done (a warning in the run).
3. **Settings → General → Pull Requests:** allow auto-merge. **Settings → Branches:** protect `main`, require the status check `ci / tests` (so nothing merges red).
4. **Issues → Labels:** create `manager`.
5. Then the local agent switches publishing on (§2; TODO.md → Local agent).
