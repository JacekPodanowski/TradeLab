---
name: todo-assign
description: Use when the owner and the agent have agreed on a plan in the conversation (a design, a fix, a feature, a research direction) and the owner wants it turned into TODO.md tasks for the model slots. Triggers: "put this into TODO", "assign the plan", "split it into tasks", "plan it for the slots", "/todo-assign".
---

# Turn the agreed plan into TODO.md tasks

You are the planner: you read what was agreed, split it into phases and tasks, give each task a model and write them into `TODO.md` by its rules. You do not do the tasks yourself; `/todo-run` runs them.

## 0. Get the newest TODO.md and its rules

`git fetch origin main` and `git pull --rebase origin main` (CLAUDE.md, Start of every session 0). Then read `TODO.md` **from its top, every rule**, and its `## Current` and `## Later` as they are now: which slots are `· WORKING` (locked: never add to them), how much work each free slot holds, which groups exist in Later.

## 1. Write down what was agreed

Read the conversation and take **the latest agreement**, not the first idea:

- A later message overrides an earlier one; the owner's word overrides yours; an option the owner turned down is out, even if you proposed it at length.
- Take only what was agreed. An idea you raised that the owner never answered is not agreed: leave it out, or ask.
- A written design or spec from this conversation (for example `docs/superpowers/specs/<date>-<topic>-design.md`) is the source; link it from each task instead of copying it.

Write the agreement as 3 to 8 bullets for the owner (goal, what gets built or checked, what is out, the owner's own steps). **An open question that changes the tasks** (which option, which order, a limit): ask it in one AskUserQuestion call before you write anything. Anything else: pick the sensible default and say so in the bullets.

If the agreement is long (several decisions, numbers, an order of switching on) and no spec holds it yet, write one: `docs/superpowers/specs/<date>-<topic>-design.md`, short, the decisions only. Tasks link to it; nothing else repeats it.

## 2. Split it into phases and tasks

- **A phase** is what can be done before the next needs its result: phase 1 = everything doable now; phase 2 waits for phase 1's code on `main`, a run's numbers, a day on the demo, an owner's step.
- **A task** is a package one session finishes and tests: small ≈ 1 h, medium ≈ a few hours, big ≈ a whole session. Bigger than big: split it. Two tasks writing the same file in the same phase: merge them or put them in one slot.
- **Every check after time is its own task** (a real run's numbers, a deploy, a day on the demo): a Haiku task in Later with **Blocked by:** the task it checks (TODO.md's "Finish completely" and CLAUDE.md "Leave it for the Keeper").
- **The owner's steps** (a key in `.env`, a decision, a switch only the owner makes) go to `## For you`, titled, and the tasks that wait for them say **Blocked by:** that title.
- **A big change that needs approval** (CLAUDE.md task G: a new service, the schema, live mode, money, a looser statistics rule) is not a task yet: it goes to `IDEAS.md` as `PROPOSED`, and the tasks that depend on it go to Later, **Blocked by:** its I-nnn.

## 3. Pick each task's model

| Model | The task |
|---|---|
| **Haiku** | runs, checks, reads and reports; a well-specified small fix with its test; doc lines; anything with a clear "passing" a short session can confirm |
| **Sonnet** | well-specified work on existing code: the files and the behaviour are named, no design choice is left |
| **Opus** | design, statistics, foundation code (engine, backtest, execution, broker, evidence, sync), a new data source, anything where the right answer is not yet known |

Pick the cheapest model that can finish the task without a design choice. A task that is part design, part routine: split it (the Opus task writes the design and leaves the routine part as a Sonnet task). A task that needs `ssh vps1`, the PC's Docker or the panel starts with **PC only.**

## 4. Write each task

Ids: the highest `T-nn` ever used + 1 (`git log -p -- TODO.md | grep -oE 'T-[0-9]+' | sort -t- -k2 -n -u | tail -1`; History keeps only 10 lines, so never trust it alone). Format:

```
#### <What it does, in plain words, ≤ 8 words> (T-nn)
<Model>. <Small|Medium|Big>. [**PC only.**] [**Blocked by:** <title (T-nn)> / <For you title> / <date>.] [Plan: <spec link>.]
<What to do, numbered steps when there are several; the decisions it must follow, not the reasons we argued about.>
Passing: <what a session checks to call it done: tests, a file on main, an ops answer, numbers>.
Then: <the follow-up it writes, if any: "a Haiku task: after a day on the demo, check …">.
**Files:** <what it writes>. **Docs:** <the one doc it updates>. ⚠ **Careful:** <files or contracts another task uses>.
```

A task that might turn out to need a big change (a schema change, live mode) says what to do then: stop, write IDEAS.md `PROPOSED`, mark the task `· STOPPED`. Every task must stand alone: a session that never saw this conversation can do it from the text, the spec and CLAUDE.md. The title says what it does; no bare ids anywhere.

## 5. Place the tasks

- **Phase 1 (doable now)** → `## Current`, a slot of the task's model: the free slot (not `· WORKING`) with the least work. A slot holds at most 3 tasks and never two big ones; full slots → open the next slot of that model (`### Sonnet 2`) with the same slot header as the others.
- **A task that needs another new task finished first** is not doable now: put it in the same slot right after that task when it is the same model and fits (one session does them in order), otherwise in Later with **Blocked by:** that task's title. Never in another Current slot, where a parallel session would start it too early.
- **Later phases** → `## Later`, under one group heading for the plan: `### <Plan name> (<spec link or IDEAS.md I-nnn>)`, each task with its **Blocked by:**. `/todo-run` and the Keeper move a task up once its blocker is gone.
- The plan came from an IDEAS.md entry: mark it `APPROVED` (if the owner approved it here) and list the task titles it became.

## 6. Commit and report

TODO.md (and the spec, IDEAS.md) need no tests. Pull again, then commit **only these files by name** (one commit: `TODO: <plan name> as N tasks`) and push to `main`.

Report to the owner, short:

- **Agreed:** the bullets from step 1, with the defaults you chose.
- **Phases:** per phase, each task as `<title> (T-nn) · <model> · <size> → <slot or Later, blocked by …>`.
- **For you:** the owner's own steps and any IDEAS.md entry waiting for approval.
- Next: `/todo-run` runs phase 1.

## Mistakes to avoid

- Planning from the first proposal instead of the last agreement, or from your own unanswered idea.
- A task that only makes sense with this conversation open ("as discussed", "the option above").
- One huge task ("build the swing score"), or a check folded into the build task (the session would hang waiting for numbers).
- A task in a `· WORKING` slot, a Sonnet task in a Haiku slot, a slot with 4 tasks or two big ones.
- A doable-now task parked in Later, or a Later task without **Blocked by:**.
- Reusing an id because History no longer shows it.
- Doing the tasks yourself after assigning them.
