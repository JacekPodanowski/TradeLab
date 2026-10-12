---
name: todo-run
description: Use when the owner asks to run the TODO.md slots (Haiku 1, Sonnet 1, Opus 1 …) or any set of tasks as subagents on chosen models, wait for all of them, report their status on request, and summarize when they finish. Triggers: "run the slots", "launch the agents", "run Opus 1 and Haiku 1", "/todo-run".
---

# Run slots as subagents

One subagent per slot (or per ad-hoc task), each on the model the owner chose, all in parallel, in the background. You are the coordinator: you launch, wait, answer status questions, then summarize. You do not do the slots' work yourself.

## 0. Overview first, and try to unblock STOPPED tasks

Before launching anything, read `TODO.md` (`## Owner's findings`, `## Current`, `## Later`) and show the owner a short overview: per slot, its tasks (title, size, open / STOPPED / WORKING), plus any Owner's findings waiting and any Later task whose **Blocked by:** looks gone now.

Then go through every `· STOPPED` task. Running this skill is the owner asking for them to be retried. Read its `Stopped:` line and sort it:

- **Fixable now**: the blocker is gone (the task it waited on is in History, a file or tool exists now, `git log` shows a fix), or another approach the task allows gets around it, or it's a bug a session can fix. Remove ` · STOPPED` from the heading, replace the `Stopped:` line with `Retry (<date>): <what changed or the new approach>`, and run it in its slot like any open task.
- **Needs the owner's permission**: an action the auto-mode denied or will deny (a VPS write, a deploy or rebuild, `ssh` writes, a cron change). **Ask before the launch**, in one AskUserQuestion call, before any agent starts: one multi-select question listing each such task as `<title>: <the exact commands/actions it needs>`, all options listed, so the owner can tick them all at once. Each granted task becomes fixable: un-stop it as above, and its `Retry` line names exactly what the owner allowed and when (`Retry (2026-10-11): owner allowed docker compose up -d db and research off --for 7m on vps1`). A task not ticked stays STOPPED.
- **Needs the owner otherwise**: a design decision or a step only a person can do. Leave it STOPPED and put it in the overview as one line saying what the owner must decide or do.
- **Can't be fixed**: leave it as it is and say why in one line.

**Also check `## Later`** (owner, 2026-10-12): go through every Later task and ask whether it can be done now (its **Blocked by:** is gone: the date passed, the result is on `main` or in History, the tool or file exists, or the wait no longer applies). If it can, move it to `## Current` into the slot of its model with the least work (TODO.md's rules), drop its `Blocked by:` line, and treat it like any open task in step 1. Unsure whether the blocker is gone: leave it in Later and say why in the overview. Do this before picking what to run, so a task just freed gets launched in this run.

Don't route around a denied permission in another form: that stays the owner's call. If a granted action is still denied when the agent runs it (the owner's answer here doesn't change the permission rules), the agent stops that task and reports the exact command, so the owner can run it or add a permission rule. Apart from the permission question, don't ask: show the overview and launch.

## 1. Pick what to run

- **No arguments / "run the slots":** after step 0, read `TODO.md` → `## Current` again. Every `### <Model> N` slot that has at least one task not marked `· STOPPED` and is not already `· WORKING` is a candidate. Skip "No open tasks." slots.
- **Named slots** ("Opus 1 and Haiku 2"): only those.
- **Ad-hoc tasks** ("check X on haiku, refactor Y on sonnet"): one agent per task, with the model given.
- **Model choice:** the owner's word wins (`haiku`, `sonnet`, `opus`, `fable`). Otherwise a slot's model is its name (`### Haiku 1` → `haiku`). For an ad-hoc task with no model given: simple/well-specified → `haiku`, code on existing code → `sonnet`, design/statistics → `opus` (CLAUDE.md Rules of work 13).

Before launching, show the owner one line per agent: `<slot or task title> → <model>` and the task titles it holds (titles, never bare ids). If the owner already listed exactly what to run, launch without asking.

## 2. Launch all at once

Send **all** Agent calls in a single message so they run in parallel. For each:

- `subagent_type`: `general-purpose`
- `model`: the chosen model
- `run_in_background`: true (default)
- `description`: `<Slot name>` or a 3-5 word task title
- `prompt` for a slot:

```
You are <Slot name>: do every task assigned to you in TODO.md, following CLAUDE.md.
Repo: C:\Users\Jacek\Stuff\Sprzety\TradeLab.
Other slots run at the same time as subagents: <list the other slot names>. Follow TODO.md's rules for parallel sessions
(mark your slot WORKING, keep its Status line current, edit only your own slot, the full suite only by the last slot working).
A task with a `Retry (<date>):` line was STOPPED before and the owner wants it retried: do it the way that line says.
<For each task the owner granted a permission for: "Owner allowed, <date>: <exact actions>". If one is still denied, stop that task and report the exact command.>
If it fails again for the same reason, mark it STOPPED again and say so in your report.
When done, end with a report in this form:
STATUS: done | partly done | stopped
TASKS: one line per task: <title> — done / STOPPED (why) / moved to Later (blocked by)
COMMITS: hashes and one-line messages, or none
CHANGED FILES: list
TESTS: what ran and the result; say if the full suite was skipped
FOR THE OWNER: anything they must do or decide, or none
```

- `prompt` for an ad-hoc task: the exact task, the files/paths it needs, what "done" means, and the same report form (minus the TODO.md slot lines unless relevant).

Keep the agent IDs/names from the results; you need them for status and follow-ups.

## 3. Wait

- Do not poll and do not sleep: each background agent notifies you when it finishes.
- Never invent or predict a result that hasn't arrived. Until every agent has reported, a finished one gets a one-line note (`Haiku 1 finished: done, 2 commits`), nothing more.
- If the owner talks to you meanwhile, answer them; the agents keep running.

## 4. Status on request

When the owner asks "status?", "how's it going?" or similar:

1. Re-read `TODO.md` → `## Current` and quote each running slot's `Status:` line (the agents keep it current) and any `· STOPPED` marks that appeared.
2. For ad-hoc agents (no Status line), say "running, no report yet" — or check the files they write (`git status -s`, `git log --oneline -5`) for visible progress.
3. Form: one line per agent: `<name> (<model>) — running | finished — <status line or result>`.

Do not message a running agent just to ask for status; it interrupts its work. Use `SendMessage` only to pass on an owner's instruction to a specific agent.

## 5. Summary when all are done

When the last agent reports, write one summary for the owner:

- **Per agent:** `<name> (<model>)`: STATUS, each task title with its outcome, commits.
- **Stopped / blocked:** every task that stopped and why, in one list.
- **For the owner:** everything they must do or decide, merged from all reports, no duplicates.
- **Tests:** whether the full suite ran (and its result); if no agent ran it and code changed, say so and offer to run `pytest -q` now.
- **Check:** look at `git log --oneline` and `TODO.md` yourself; if a report claims a commit or a History line that isn't there, say so plainly.

Keep it short: the owner reads titles and outcomes, not process.

## Mistakes to avoid

- Launching agents one per message (they then run one after another in your attention; send them together).
- Skipping step 0: STOPPED tasks get their look before the launch, not after.
- A slot whose tasks are all still STOPPED after step 0: don't launch it.
- Un-stopping a task whose blocker is a denied permission the owner hasn't granted.
- Leaving a Later task there that can already be done: check them all in step 0 and move the ones that can run now.
- Running a slot already `WORKING` (another session holds it).
- Doing a slot's work yourself while waiting.
