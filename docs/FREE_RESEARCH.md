# Research: the WebHarvester's free agents

Web research runs on **OpenCode's free models**, not on our Claude quota (owner, 2026-10-02/03). The Lab
runs the agents by itself; the Executor (EXECUTOR.md Task 5, the only agent that writes topics) sets the
topics (the Inventor adds its questions, `for: inventor`) and the Executor reviews the results. Nobody launches a
research agent by hand any more (the Researcher subagent is retired).

## The pieces

For the Executor and every agent session the WebHarvester is a **black box**: never open its folder unless the owner explicitly asks. Only the owner and the Lab's code touch it.

| Piece | Where | Who writes it |
|---|---|---|
| The topic list | `research/topics.yaml`: each topic with the Executor's estimate `searches: <n>` (~10 medium, the default; ~25 big; max 50; an agent may go past it on a promising lead), written into the topic file as its search budget | the Executor |
| The agents' repo | `WebHarvester/` next to TradeLab on the PC (its own git repo) | the owner: `researcher.md` (the agents' instructions), `tools/` (tools for them, empty for now) |
| A topic waiting | `WebHarvester/queue/<id>.md` | the Lab, from the topic list |
| An agent's answer | `WebHarvester/results/<id>.md` | the agent |
| An agent's drafts | `WebHarvester/strategies/<family>/v1.tsf.yaml`, `WebHarvester/formations/<id>.yaml`, each linked from its answer (`**File:** ...`) | the agent |
| The drafts' log | `research/intake.jsonl`: one line per draft (imported, invalid, duplicate, refused, waiting; `archived` from the auto-archive) | the Lab (`research/intake.py`) |
| The answer for review | `research/inbox/free/<id>.md`, with Python's **draft check** at its end | the Lab copies it here and deletes it from WebHarvester (its git history keeps it) |
| What the agents see of TradeLab | `WebHarvester/brief/`, three files (owner, 2026-10-09: fewer to read; T-67): `how.md` (research/brief/format.md, the engine's vocabulary, the two generic examples), `known.md` (their failed drafts with the numbers, failed.md's lines, our names, leads seen or dropped, the sources and blocked sites earlier results used), `costs.md` | the Lab (`write_brief`), every sync |
| The agents' draft check | `WebHarvester/tools/check_draft.py` → `python -m tradelab.research.draftcheck` (our validator, from the read-only source in their container; the symbols from brief/costs.md) | TradeLab (T-65) |
| The state | `results/HARVESTER.md` (and `tradelab research harvester status`); the panel's WebHarvester page, with one live line on how the running agent is doing (its searches, the files it wrote, refused actions, its latest step: `WebHarvester/live.json`, every 5 s; the card asks again every 5 s while the page is open, reading that folder read-only) | the Lab |

## How it runs

1. **The `harvester` service** (docker-compose.yml) runs one agent at a time, all the time: the first topic
   in `queue/` **in the Executor's order** (its place in `research/topics.yaml`, top first; the idle topic last)
   → `opencode run -m opencode/big-pickle`, told to read `researcher.md` and `brief/`, write
   `results/<id>.md` and each draft file, and check the drafts with `tools/check_draft.py`. **Big Pickle first** (owner, 2026-10-07); since 2026-10-28 (T-216) a silent Big Pickle (0 searches in 15 min) falls to the free models `opencode models` lists (up to 2, never a guessed name), and after 2 silent topics in a row the next model goes first; `harvester_ping` tries them all. **The first attempt
   gets 60 minutes, the second 90** (owner, 2026-10-22: was an hour each; a topic once cycled 12 h through the free models). **A failed attempt never restarts the container** (self-healing): the topic is tried again in the same process after a backoff (10 min, then 30 min; `BACKOFF_S`) while the next topic runs, and after 3 failed attempts (`MAX_TRIES`) it is skipped to `failed/` and runs again by itself **24 h later** (owner, 2026-10-27), each
   time it fails (`apply_retry`, `retry_at` in the topic's state); `tradelab research harvester rerun` runs it now. The one hard exit (code 4, reason logged as `UNRECOVERABLE`) is when 6 topic attempts in a row failed over 12 hours with no success. A bug raised inside a run counts as a failed attempt (`exception`), it does not stop the loop.
   **The free limit named by OpenCode** (T-179: a quota, a rate limit or an expired key in a failed attempt's output, `quota_hit`) makes it wait at once, for 10 minutes flat, whatever reset time the message gives (owner, 2026-10-20: try again as often as we can), the topic not counted as a failure; the panel and results/HARVESTER.md say `free limit hit (message): waiting until ...`. **An agent with 0 searches or page reads after 15 minutes is killed as `stalled`** (owner, 2026-10-24; `STALL_S`; the attempt then counts like a timeout). **Every failed attempt is logged** (T-198): per topic the last 5 in data/research/harvester_status.json and under the topic in results/HARVESTER.md (`↳` lines: reason, minutes, exit code, searches, last lines), and one line each in `WebHarvester/failures.jsonl` (topic, attempt, model, reason, error, secs, searches, exit); the status JSON also carries `failure_counts` and `last_failures`. Reasons: timeout / stalled (0 searches in 15 min) / free_limit / auth / provider_error / empty / no_answer / exception. `tradelab research harvester failures` shows the counts per reason and the latest ones.
   **Two failures in a row = the free limit?** (the fallback for a failure with no known text) It waits
   1 hour (owner, 2026-10-07), then goes on. An empty queue: it looks again every minute. **While research is asleep** (the
   panel's Sleep, meditation) the Lab writes `paused` in the WebHarvester folder: no agent starts, a running one is
   stopped and its topic stays first in the queue, nothing counted (owner, 2026-10-06: Sleep stops the heavy work).
2. **The research worker** (every 30 s, research ON or OFF; `research/harvester.py`): the `paused` flag (set
   while research is asleep, removed on waking), new topics → `queue/`
   (each file carries its place in the list; a waiting topic's place is updated when the list is reordered),
   finished results → `research/inbox/free/`, and **their drafts into the library** (owner, 2026-10-09; T-64,
   `research/intake.py`): every linked draft file (and every `# formations/<id>.yaml` or
   `# strategies/<family>/vN.tsf.yaml` block) is refused when over 20 KB, not YAML, with a `python:` block or a bad
   name; a duplicate when its rules (a fingerprint, not the name) match a file we have or archived or an earlier
   draft, its title was dropped (research/dropped.jsonl), or failed.md names it; invalid on our validator's errors, or on its **dry run** (`research/dryrun.py`: on a year of our bars it never fires, or its trigger fires but its side's filters never pass with it, or a formation's true bars mostly follow a true bar, a state, not an event; the reason reaches the agents' known.md);
   otherwise **imported**: stamped (`meta.source: <topic>#<item>`, `author: webharvester`, `lineage.origin:
   harvester`; a formation's `source.harvest`), `h_<name>` on a clash, written to `strategies/<name>/v1.tsf.yaml`
   (+ `{enabled: false}  # harvested <topic> <date>` in control/portfolio.yaml) or `formations/<id>.yaml`
   (`status: untested`). The backfill runs them behind the Inventor's and the Executor's new versions; while the
   research queue holds 12 h or more (data/research/status.json) drafts wait in data/research/intake/ and are
   taken later. The inbox file gets a `## TradeLab import` section; the draft files leave WebHarvester (its git
   keeps them); results/HARVESTER.md lists the latest under **Imports**,
   `brief/` (refreshed: how.md, known.md, costs.md; the sources each result named and the sites it found
   blocked are kept in data/research/harvester.json for known.md), `results/HARVESTER.md`. The Lab publishes `research/inbox/` with its
   reports, so a cloud Executor sees the results too.
2b. **The idle topic** (owner, 2026-10-07): with nothing waiting in the queue and no agent running, the sync queues
   `explore-<date>-<time>` at most every 10 minutes, always the same topic: "Search for the strategies we haven't
   tested yet: search in a random direction, search random sources" (the agent picks both; it skips what brief/known.md
   lists). The free agents never idle; HARVESTER.md lists the latest five. **At most 12 idle reports** (`explore-*`)
   may wait in `research/inbox/free/` (owner, 2026-10-10; 12 since 2026-10-12): at 12 the idle topic stops until the Executor clears them
   (`EXPLORE_INBOX_MAX` in harvester.py).
2c. **The daily news** (owner, 2026-10-12): every day from 05:00 Polish time the sync queues `news-<yyyymmdd>` first
   in the queue (after the one running): the last 24 hours' market news for our symbols, the calendar ahead, the
   whole picture (risk-on or off, the dollar, rates, volatility), dated sources only, no drafts. Its result goes to
   `research/news/<yyyymmdd>.md` (the last 14 days), not the inbox: nobody reviews it; the Researcher reads it
   (RESEARCHER.md). The crowd's mood (the Fear & Greed indexes) is not the agents' job: the Lab reads it itself
   (`research/sentiment.py`, results/SENTIMENT.md).
3. **The Executor** reviews each result like any inbox file (CLAUDE.md task B, EXECUTOR.md task 4: keep / merge /
   drop; an imported draft only once it survives its tests: then it checks the file codes the item's rules),
   deletes it, and removes the topic from `research/topics.yaml`. A topic that finishes runs once; to run it again,
   give it a new id. A failed topic is retried 24 h after each failure (see step 1).

## The one-time converter (owner, 2026-10-09)

The reports that waited in research/inbox/free/ before T-64 carry their STRATEGY and FORMATION items as text. The
harvester turns them into draft files once, so nobody does it by hand (`research/convert.py`):

1. `tradelab research harvester convert` (on the Lab): one job `WebHarvester/convert/<id>.md` per waiting report
   with a STRATEGY or FORMATION item (the report and the instructions; broker or tool reports get none).
2. **The harvester runs a convert job first**, before any topic (owner, 2026-10-09), one at a time: no web
   search, at most 45 minutes, the topics' tries / reset / limit rules (a second failure → `convert/failed/`); the
   agent writes the drafts, checks them with `tools/check_draft.py` and lists them in `results/convert-<id>.md`.
   No idle topic is queued while a convert job waits. A catalogue (`### n · title` items, the chart-pattern
   reports) is split into jobs of 8 items. **The chart-pattern catalogues went to the Executor** (owner,
   2026-10-09: the agents coded the first 8 wrong): their jobs wait in `convert/manager/` and are never queued again.
3. The sync imports them like any draft (the source `<id>#<item>`) and appends the `## TradeLab import` section to
   the **original** inbox file, which stays whole. results/HARVESTER.md shows the jobs still waiting. An answer with
   no draft (and no `No file:` reason per item) is queued **once more**; a second one, or an explained one, adds
   `No draft: <why>` under `## TradeLab import` and is listed in HARVESTER.md ("Converter, no draft"). One job again
   by hand: `tradelab research harvester convert --again <id>` (clears its ledger entry, queues it; T-76).

## Safety

The free models' providers may use what the agents read to train their models (owner, 2026-10-06), so the agents
see **only what we copy for them**, never a path into TradeLab:
- The `harvester` container mounts **only** the WebHarvester repo, the source code (read-only, for the runner)
  and OpenCode's login file: never the TradeLab repo, `.env` or `data/`. What they need from TradeLab is in
  `brief/`, as copies: the format, generic examples (archived textbook ideas), failed.md, our costs, the engine's
  vocabulary. **Never** the compendium, worked.md, under_test.md, our strategies or formations, results or numbers of ours
  beyond failed.md. `research/brief/README.md` says what may go in.
- WebHarvester's `opencode.json` allows the shell (the agents use `curl` for the GitHub API and Reddit's RSS),
  denies any folder outside theirs and the TradeLab folder (since 2026-10-09: `ask` made a headless run refuse the
  read and end with nothing saved; a denial is only an error the agent reads, and it goes on). The shell is
  why **the agents never run on the PC itself**: there it could read TradeLab and `.env`. `tradelab research
  harvester run` refuses outside the container unless `--on-host` is given. (Residual: in the container the
  shell can read the mounted source code and the OpenCode login; no secrets of ours.)
- No source checks (owner, 2026-10-06: the agents don't invent data); the Executor judges each item on its rules and evidence.
- The agents use their tools as they are: no disguised browsers, no getting around a site's block. Reddit
  is read through its RSS, one request at a time; a blocked site is reported as blocked.

## Commands

```
tradelab research harvester status        the agent, the queue, each topic's state
tradelab research harvester sync          the Lab's half once (the worker does it every 30 s)
tradelab research harvester check <file> an inbox file's draft blocks validated by hand
python -m tradelab.research.draftcheck <files>   the agents' own check (run from WebHarvester/: tools/check_draft.py)
docker compose restart harvester          the agents' runner picks up new code (it doesn't restart by itself)
docker compose up -d harvester            start the agents (docker compose logs -f harvester)
```

The OpenCode login comes from `.env`: `OPENCODE_AUTH` holds `~/.local/share/opencode/auth.json` in base64
(`python scripts/opencode_auth_to_env.py` puts it there; run it again after `opencode auth login`). The container
writes it back to its own auth.json at start and drops the variable before the agents run; it never gets the rest
of `.env`.
