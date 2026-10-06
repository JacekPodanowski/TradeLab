# Research: the WebHarvester's free agents

Web research runs on **OpenCode's free models**, not on our Claude quota (owner, 2026-10-02/03). The Lab
runs the agents by itself; the Manager only sets the topics and reviews the results. Nobody launches a
research agent by hand any more (the Researcher subagent is retired).

## The pieces

For the Manager and every agent session the WebHarvester is a **black box**: never open its folder unless the owner explicitly asks. Only the owner and the Lab's code touch it.

| Piece | Where | Who writes it |
|---|---|---|
| The topic list | `research/topics.yaml`: each topic with the Manager's estimate `searches: <n>` (~10 medium, the default; ~25 big; max 50; an agent may go past it on a promising lead), written into the topic file as its search budget | the Manager |
| The agents' repo | `WebHarvester/` next to TradeLab on the PC (its own git repo) | the owner: `researcher.md` (the agents' instructions), `tools/` (tools for them, empty for now) |
| A topic waiting | `WebHarvester/queue/<id>.md` | the Lab, from the topic list |
| An agent's answer | `WebHarvester/results/<id>.md` | the agent |
| The answer for review | `research/inbox/free/<id>.md` | the Lab copies it here and deletes it from WebHarvester (its git history keeps it) |
| The state | `results/HARVESTER.md` (and `tradelab research harvester status`); the panel's WebHarvester page | the Lab |

## How it runs

1. **The `harvester` service** (docker-compose.yml) runs one agent at a time, all the time: the first topic
   in `queue/` **in the Manager's order** (its place in `research/topics.yaml`, top first; a retried topic goes
   behind the untried ones) → `opencode run -m <free model>`, told to read `researcher.md` and `known.md` and write
   `results/<id>.md`. A model that brings no file → the next free model (`opencode models`, `-free`).
   A topic no model answers twice → `failed/`. **Two topics failing in a row = the free limit:** it waits
   2 hours, then goes on. An empty queue: it looks again every minute. **While research is asleep** (the
   panel's Sleep, meditation) the Lab writes `paused` in the WebHarvester folder: no agent starts, a running one is
   stopped and its topic stays first in the queue, nothing counted (owner, 2026-10-06: Sleep stops the heavy work).
2. **The research worker** (every 30 s, research ON or OFF; `research/harvester.py`): the `paused` flag (set
   while research is asleep, removed on waking), new topics → `queue/`
   (each file carries its place in the list; a waiting topic's place is updated when the list is reordered),
   finished results → `research/inbox/free/`, `known.md` (our strategies, formations, archived ones, leads
   and drops: what the agents skip), `results/HARVESTER.md`. The Lab publishes `research/inbox/` with its
   reports, so a cloud Manager sees the results too.
3. **The Manager** reviews each result like any inbox file (CLAUDE.md task B: keep / merge / drop, apply),
   deletes it, and removes the topic from `research/topics.yaml`. A topic runs once; to run it again, give
   it a new id.

## Safety

- The `harvester` container sees **only** the WebHarvester repo, the source code (read-only) and OpenCode's
  login file: never the TradeLab repo, `.env` or `data/`. The agents get topics and names, nothing private.
- WebHarvester's `opencode.json` sets the shell and files outside its folder to `ask`, which a headless run
  refuses. (Denying a tool outright makes OpenCode's free tier refuse the run.)
- Free models invent URLs and numbers: check every item's source before keeping it.
- The agents use their tools as they are: no disguised browsers, no getting around a site's block. Reddit
  is read through the search tool's snippets; a blocked site is reported as blocked.

## Commands

```
tradelab research harvester status        the agent, the queue, each topic's state
tradelab research harvester sync          the Lab's half once (the worker does it every 30 s)
tradelab research harvester run --once    one topic now, on this PC (needs opencode installed)
docker compose up -d harvester            start the agents (docker compose logs -f harvester)
```

The OpenCode login (`~/.local/share/opencode/auth.json` on the PC) is mounted read-only; log in once with
`opencode auth login` on the PC if it is missing.
