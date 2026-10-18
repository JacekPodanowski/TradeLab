---
name: sumup
description: Brief the owner on what changed in the TradeLab repo recently - the agents' report from RAPORT.md (what each agent did), the significant steps and progress, the ideas the agents proposed, what is waiting for the owner, and the long-term direction. Use whenever the owner types /sumup, or asks to catch up, "what happened", "what's new", "what did the routines do", "sum up the last week", "what's waiting for me", "brief me". The window comes from RAPORT.md (the days since the last audit) unless the owner types one: a commit count ("154 commits") or a span ("3 days", "1 week", "1 month"). It changes no file except RAPORT.md (only on the owner's `clear`, see the end of the brief), and commits nothing.
---

# Sumup: the brief for the owner

A brief of TradeLab for a time window, written for the owner (Jacek), who sets direction and approves big steps. Its job: in one screen, what moved, what it means for the goal, and what needs the owner's answer. It gathers and reads; it edits only RAPORT.md, and only when the owner says `clear`; it never commits or pushes.

## 0. Fetch incoming changes

## 1. Read the window

The argument is the text after `/sumup`. **RAPORT.md sets the window** (owner, 2026-10-15): the agents' entries
there say what happened and which days the owner wants to review.

- empty: the window is what RAPORT.md covers, from the date on its `Last audit:` line (or from its oldest entry when
  there is none) to today. The brief counts the days in that window and reports on them.
- a span the owner pastes into RAPORT.md ("a month", "last day", "whole", or any span): that becomes the window and is
  read the same way as a typed span. It is the exception to the empty rule: the owner changes the duration there, not
  here. "whole" means from the oldest entry in RAPORT.md.
- `<N> commits` (or a bare `<N>` after the word commits): the last N commits on `origin/main`
- `<n> hour(s)` / `day(s)` / `week(s)` / `month(s)`: since `<n> <unit> ago` (a month is 30 days)
- anything else: say in one line which forms are accepted, then use the RAPORT.md window

Note the start date and the end date (today) for the header, and the number of days between them: that count is the
RAPORT's title. A commit window may cover a different number of days than a span: state the real dates it covers.

## 2. Gather (fetch and read only)

**Start from RAPORT.md.** The agents already wrote what they did there, so the report needs nothing from git. Run git only when something in RAPORT.md is unclear, or when the owner typed a commit count. Then start with `git fetch origin main` and read history from `origin/main`; the files are read from the working tree, because that is where the agents edit.

Use the window flag everywhere, always quoted as one argument: `--since="<n> <unit> ago"` for a span (e.g. `--since="3 days ago"`), `-n <N>` for a commit count, `--since="<start date>"` for the RAPORT window. An unquoted span is split into words by the shell and git rejects it.

- **What each agent did:** [RAPORT.md](RAPORT.md), the entries dated inside the window, one section per agent (Inventor, Developer, Keeper, Researcher, Executor, Sessions). This is the agents' own account of their runs: take it as written. Don't search the git log, PLAN.md or the reports to rebuild what an agent did; RAPORT.md already holds it. Open a report only to check one number the brief quotes.
- **Commits (only when git was read):** `git log origin/main <window> --no-merges --format="%h|%ad|%s" --date=short`. Group by the subject's prefix: `lab:` (the Lab publishing results), `inventor:`, `developer:`, `manager:`, `keeper:`, `researcher:`, `ops:`; no prefix = a session of the owner or a cloud session. **Count the `lab:` commits, don't list them.** They are often most of the count (on 2026-10-13, 285 of 430 commits in 3 days): say so in the header rather than letting the total look like progress.
- **Strategy switches (what trades):** `git log origin/main <window> -p --format= -- control/portfolio.yaml | grep -E "^\+.*(enabled: true|pin:|prune:)"`: families switched on, pinned or pruned. Ignore the rest of the diff; most of its lines just move.
- **New files:** `git log origin/main <window> --diff-filter=A --name-only --format= -- strategies/ formations/ ':(exclude)*/archive/*' | sort -u | wc -l`: a count only. Most are harvested drafts and discovery candidates, so never list them; name the ones a History or Last-runs line names.
- **What got finished:** `git log origin/main <window> -p --format= -- TODO.md | grep -E "^\+[0-9]{4}-[0-9]{2}-[0-9]{2} ·"`: the History lines added in the window (the file itself keeps only the 10 newest).
- **Ideas proposed:** `git log origin/main <window> -p --format= -- IDEAS.md | grep -E "^\+### I-"`.

Then read, from the working tree:
- **TODO.md:** Owner's findings, For you, Current, Later (with **Blocked by:**), and the slots in flight: `grep -nE "^#+ .*· (WORKING|STOPPED)" TODO.md` finds the marked headings (the rules at the top of the file also mention these words, so anchor the grep to headings), then read each one's `Status:` or `Stopped:` line.
- **IDEAS.md:** the Open section (the `PROPOSED` items waiting for the owner).
- **PLAN.md:** Goal, Phase 4 target, "Where we stand", Directions (titles), Inventions (titles and their state), For the Inventor / Executor.
- **knowledge/worked.md:** the count of the Proven entries.
- **results/SINCE.md:** the Lab's latest changes and the decisions it left.

Never read `.env` or anything under `data/`. Take numbers only from the reports (results/*.md, results/data/*.csv) as they are written, never from your own arithmetic on trades.

## 3. Write the brief

**Who reads it:** the owner, in the terminal. Plain English, short sentences. TradeLab's own words are fine (R, placebo, 10Y, holdout) but say what a term means in a few words the first time it matters.

**Rules that matter:**
- **Name every task by its title first**, the id in brackets after: `Stop the evolver failing on an archived family (T-xx)`. Never an id alone (CLAUDE.md, start of session, 4).
- **Money in R, not currency.** No account numbers, no money amounts, no e-mail addresses, no secrets.
- **Pick the significant, not the complete.** The most important achievements of the window, not a commit list. Say what came out of a step, not that it happened.
- **Keep the standing sections whole.** For you, the owner's findings and the PROPOSED ideas show the current state, whatever the window, because they are what the owner must act on now. Tasks the owner moved to Later are rough or parked: leave them out, unless the owner asks to see them (see the end of the brief).
- **Say what is uncertain.** A Lab draft, a number still short of 100 trades, a verdict the Lab hasn't written: label it so.
- **Ideas:** summarise each in English, with its state (PROPOSED, waiting for the owner; or an Inventor's idea still being tested). IDEAS.md is partly in Polish; the brief is in English.
- **Empty is an answer:** if a section has nothing, write "nothing" on one line. Don't drop the section.

**Structure, in this order** (the last two parts: `RAPORT`, then a divider `---`, then `FOR YOU`):

**Header:** `Sumup · <window and where it came from: "RAPORT.md since <date>", "RAPORT.md whole", or the owner's typed span> · <start> → <today> · <N> days`, plus `<N> commits (<L> Lab, <M> routines and sessions)` only when git was read.

## RAPORT

**Title line:** `RAPORT · <N> days since <last audit date, or the window start>`. Then the overview: 2 to 3 sentences in bold where it matters, the big picture of those days: what got proven or built, what the Lab found, what is waiting.

### Long-term direction
Three to five lines: the goal and the Phase 4 target with the current score (from PLAN.md's line, as written), the "Where we stand" summary, then the current Directions, one line each (title only).

### What each agent did
From RAPORT.md, the window's entries, one block per agent. Each block is a one-line overview, then the most important achievements as bullets. Summarise in your own words; never copy an entry.
- **Inventor:** the overview line, then 3 to 6 bullets: what it invented or built, what came back from the Lab and what that showed, what it decided, what waits. Its numbers come from the reports it cites.
- **Developer:** the overview line, then 2 to 4 bullets: the task it built, how it was tested, what now works, what's left.
- **Researcher:** the overview line, then 2 to 4 bullets: the regime in a few words, the laws it added, changed or tested, and their verdicts.
- **Executor:** 1 to 2 short bullets: its decisions and handoffs.
- **Keeper:** one line: how many runs, and "all ok" when every entry is `ok`. Name only the entries that are not `ok`, with what was fixed or asked. Never give an `ok` run its own bullet.
- **Sessions:** one bullet per entry under Sessions.
An agent with no entry in the window gets "no run" on one line. Keep each block short when the window is short; a longer window adds the important achievements of its days, never more bullets for the same agent than its limit above.

### Strategies and the Lab
- Proven count and any new proven strategy in the window (knowledge/worked.md), then the total.
- What trades on the demo (families `enabled: true` in control/portfolio.yaml).
- What the Lab archived in the window, and whether it reports healthy (the latest routine run says `Lab ok` or `broken: …`).

### Ideas
- The PROPOSED items still open in IDEAS.md (title, one line on what each would give).
- Two or three new ideas from the window (PLAN.md Inventions, For the Inventor).

### In flight
Each `· WORKING` slot with its Status line; each `· STOPPED` task with its `Stopped:` reason. If none, say so.

---

## FOR YOU
This part comes last and is always given in full. It is what blocks the research: the owner's answers unblock the Lab's work. Never shorten it, cut it to fit the screen, or drop a category; write "nothing" on one line for an empty one.

Numbered, so the owner can answer "1 yes":
- **Every For you item in TODO.md:** title and the decision it asks for, one line each. A demo switch ("Switch X on for the demo?") is the Executor's now (EXECUTOR.md, the demo account); list it only while it still waits in For you, and say so.
- **The owner's findings still open** (TODO.md → Owner's findings), each bullet.
- **Every IDEAS.md item waiting for APPROVED or REJECTED:** title and the decision asked.
- **Research waiting on the owner:** any topic or result the Lab cannot continue without an answer.

**The proposal (the last part of the brief, after the numbered list):** for every numbered item, one line on the best way to clear it, and the owner's options. Write it as a proposal, not a question: the best route, why, and what it costs the owner (usually one reply or one click). Give the cheapest route first. Then offer to do it:
- for each item the agents can do alone (an Executor, Keeper or Developer step, a Sonnet or Haiku task, an edit to TODO.md or IDEAS.md), say which slot would take it and offer to create or start that task;
- for each item only the owner can decide or do (a yes or no on an idea, a key, a step on the PC or the VPS), say exactly what the owner must answer or run, and offer to prepare the rest around it;
- end with one line that tells the owner how to answer ("say `1 yes, 3 do`" or "all"), and wait for that answer. Do not start any of the work: `/sumup` changes no file (RAPORT.md excepted, on `clear`).

Aim for one screen for the RAPORT part on a few days' window; a longer window keeps the same number of bullets per agent, it doesn't add more. The "FOR YOU" section is the one part never cut to fit: it stays whole, at the end, however long it is.

### Show the Later tasks (asked last, default no)
The Later tasks (TODO.md → Later) are left out of the brief by default. After the proposal, ask one line:
"Show the tasks you moved to Later too? Answer `later` or `no` (default: no)." On `later`, review every Later task (TODO.md → Later) against this window's
changes (RAPORT.md, and the commits only when git was read) and show only the ones that now either **are unblocked**
(their **Blocked by:** is gone: the result landed, the date passed, the fix is in) or **could be useful now** (it would
help a result or a decision in this window). Add a last block, "Later", with each one by title, then its id, and one
line: why it is unblocked or useful now. Say in one line how many were reviewed and how many were kept back. Tasks
still blocked, or not useful now, stay out. On `no`, or no answer, leave the Later tasks out entirely.

### Clear RAPORT.md (asked last, the owner decides)
When the window's RAPORT.md entries were part of the brief, ask one question after the proposal, on its own line:
"Clear RAPORT.md? It keeps the last 3 entries of each agent and removes the rest, and saves today's date as the audit
date. Answer `clear` or `no`." Ask it even when the owner's numbered answer is pending: it is separate.

On `clear` (and only then):
- For each agent section (Inventor, Developer, Keeper, Researcher, Executor, Sessions) keep its 3 newest entries (the
  lines starting `- `), remove the rest. Keep every section header and every entry's text exactly as written. A section
  with 3 or fewer entries stays whole.
- Under `## Audits` at the top of RAPORT.md, replace the line with the last audit date only:
  `- Last audit: <today, YYYY-MM-DD>, the owner read the brief; entries up to this date were read.` Keep one line, the
  latest; an older audit date is simply replaced.
- Write only RAPORT.md. Don't commit or push it: the owner's next commit carries it.

On `no`, change nothing and say so in one line.

## Notes

- The brief reads what the Lab already wrote. It doesn't run a Lab check; for a live look at the VPS, the owner uses `tradelab doctor` or `tradelab ops ask`.
- Don't save the brief to a file unless the owner asks.
