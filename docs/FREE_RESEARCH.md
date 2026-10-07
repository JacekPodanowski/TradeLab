# Research: the WebHarvester's free agents

Web research runs on **OpenCode's free models**, not on our Claude quota (owner, 2026-10-02/03). The Lab
runs the agents by itself; the Manager sets the topics (the Inventor adds its questions, `for: inventor`) and
reviews the results. Nobody launches a
research agent by hand any more (the Researcher subagent is retired).

## The pieces

For the Manager and every agent session the WebHarvester is a **black box**: never open its folder unless the owner explicitly asks. Only the owner and the Lab's code touch it.

| Piece | Where | Who writes it |
|---|---|---|
| The topic list | `research/topics.yaml`: each topic with the Manager's estimate `searches: <n>` (~10 medium, the default; ~25 big; max 50; an agent may go past it on a promising lead), written into the topic file as its search budget | the Manager |
| The agents' repo | `WebHarvester/` next to TradeLab on the PC (its own git repo) | the owner: `researcher.md` (the agents' instructions), `tools/` (tools for them, empty for now) |
| A topic waiting | `WebHarvester/queue/<id>.md` | the Lab, from the topic list |
| An agent's answer | `WebHarvester/results/<id>.md` | the agent |
| The answer for review | `research/inbox/free/<id>.md`, with Python's **draft check** at its end | the Lab copies it here and deletes it from WebHarvester (its git history keeps it) |
| What the agents see of TradeLab | `WebHarvester/brief/`: copies of `research/brief/*` (the result format, generic examples), `knowledge/failed.md`, our cost table and the engine's vocabulary | the Lab (`write_brief`), every sync |
| The state | `results/HARVESTER.md` (and `tradelab research harvester status`); the panel's WebHarvester page | the Lab |

## How it runs

1. **The `harvester` service** (docker-compose.yml) runs one agent at a time, all the time: the first topic
   in `queue/` **in the Manager's order** (its place in `research/topics.yaml`, top first; the idle topic last)
   → `opencode run -m opencode/big-pickle`, told to read `researcher.md`, `known.md` and `brief/` and write
   `results/<id>.md`. **One model: Big Pickle** (owner, 2026-10-07: no switching between models). **At most an
   hour per attempt** (a topic once cycled 12 h through the free models). **The first failed hour resets it**
   (owner, 2026-10-07): the runner exits, Docker restarts the container with a fresh OpenCode, and the same topic
   runs again; its second failed hour → `failed/` (the Manager splits it into smaller topics, a new id each).
   **Two failures in a row = the free limit?** It waits
   1 hour (owner, 2026-10-07), then goes on. An empty queue: it looks again every minute. **While research is asleep** (the
   panel's Sleep, meditation) the Lab writes `paused` in the WebHarvester folder: no agent starts, a running one is
   stopped and its topic stays first in the queue, nothing counted (owner, 2026-10-06: Sleep stops the heavy work).
2. **The research worker** (every 30 s, research ON or OFF; `research/harvester.py`): the `paused` flag (set
   while research is asleep, removed on waking), new topics → `queue/`
   (each file carries its place in the list; a waiting topic's place is updated when the list is reordered),
   finished results → `research/inbox/free/` (with the **draft check**: every `# formations/<id>.yaml` or
   `# strategies/<family>/vN.tsf.yaml` block run through our validator, appended as `## TradeLab draft check`),
   `brief/` (refreshed), `known.md` (our strategies, formations, archived ones, leads
   and drops: what the agents skip), `results/HARVESTER.md`. The Lab publishes `research/inbox/` with its
   reports, so a cloud Manager sees the results too.
2b. **The idle topic** (owner, 2026-10-07): with nothing waiting in the queue and no agent running, the sync queues
   `explore-<date>-<time>` at most every 10 minutes, always the same topic: "Search for the strategies we haven't
   tested yet: search in a random direction, search random sources" (the agent picks both; it skips known.md and
   failed.md). The free agents never idle; HARVESTER.md lists the latest five.
3. **The Manager** reviews each result like any inbox file (CLAUDE.md task B, MANAGER.md task 4: keep / merge /
   drop; a valid draft is reviewed against the item's rules, then kept: nothing enters testing without the
   Manager),
   deletes it, and removes the topic from `research/topics.yaml`. A topic runs once; to run it again, give
   it a new id.

## Safety

The free models' providers may use what the agents read to train their models (owner, 2026-10-06), so the agents
see **only what we copy for them**, never a path into TradeLab:
- The `harvester` container mounts **only** the WebHarvester repo, the source code (read-only, for the runner)
  and OpenCode's login file: never the TradeLab repo, `.env` or `data/`. What they need from TradeLab is in
  `brief/`, as copies: the format, generic examples (archived textbook ideas), failed.md, our costs, the engine's
  vocabulary. **Never** the compendium, under_test.md, our strategies or formations, results or numbers of ours
  beyond failed.md. `research/brief/README.md` says what may go in.
- WebHarvester's `opencode.json` allows the shell (the agents use `curl` for the GitHub API and Reddit's RSS),
  `ask`s for any folder outside theirs (a headless run refuses it) and denies the TradeLab folder. The shell is
  why **the agents never run on the PC itself**: there it could read TradeLab and `.env`. `tradelab research
  harvester run` refuses outside the container unless `--on-host` is given. (Residual: in the container the
  shell can read the mounted source code and the OpenCode login; no secrets of ours.)
- No source checks (owner, 2026-10-06: the agents don't invent data); the Manager judges each item on its rules and evidence.
- The agents use their tools as they are: no disguised browsers, no getting around a site's block. Reddit
  is read through its RSS, one request at a time; a blocked site is reported as blocked.

## Commands

```
tradelab research harvester status        the agent, the queue, each topic's state
tradelab research harvester sync          the Lab's half once (the worker does it every 30 s)
tradelab research harvester check <file> an inbox file's draft blocks validated by hand
docker compose restart harvester          the agents' runner picks up new code (it doesn't restart by itself)
docker compose up -d harvester            start the agents (docker compose logs -f harvester)
```

The OpenCode login (`~/.local/share/opencode/auth.json` on the PC) is mounted read-only; log in once with
`opencode auth login` on the PC if it is missing.
