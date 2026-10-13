---
name: sumup
description: Brief the owner on what changed in the TradeLab repo recently - the commits, the significant steps and progress, the ideas the agents proposed, what is waiting for the owner, and the long-term direction. Use whenever the owner types /sumup, or asks to catch up, "what happened", "what's new", "what did the routines do", "sum up the last week", "what's waiting for me", "brief me". Takes an optional window - a commit count ("154 commits") or a span ("3 days", "1 week", "1 month"); with no window it gives a week recap, then a summary of each of the last 3 days, the last 24 hours in the most detail. Read-only: it changes no file and commits nothing.
---

# Sumup: the brief for the owner

A brief of TradeLab for a time window, written for the owner (Jacek), who sets direction and approves big steps. Its job: in one screen, what moved, what it means for the goal, and what needs the owner's answer. It gathers and reads; it never edits, commits or pushes.

## 1. Read the window

The argument is the text after `/sumup`:

- empty: the last **7 days**: a week recap, then the last 3 days, the **last 24 hours** as the focus
- `<N> commits` (or a bare `<N>` after the word commits): the last N commits on `origin/main`
- `<n> hour(s)` / `day(s)` / `week(s)` / `month(s)`: since `<n> <unit> ago` (a month is 30 days)
- anything else: say in one line which forms are accepted, then use 7 days

Note the start date and the end date (today) for the header. A commit window may cover a different number of days than a span: state the real dates it covers.

**The shape of the brief:** a **week recap** of the whole window (the short overview), then **three day summaries**: the day before yesterday, yesterday, and the **last 24 hours** (today so far, or the 24 hours before now). The last 24 hours get the most detail and are the focus. A window of 3 days or less skips the week recap and gives its days the same treatment. Check the commit dates to assign each commit to its day.

## 2. Gather (fetch and read only)

Start with `git fetch origin main`. Commit history comes from `origin/main`; the files are read from the working tree, because that is where the agents edit (say in the header if the checkout is behind: `git rev-list --count HEAD..origin/main`).

Use the window flag everywhere, always quoted as one argument: `--since="<n> <unit> ago"` for a span (e.g. `--since="3 days ago"`), `-n <N>` for a commit count. An unquoted span is split into words by the shell and git rejects it.

- **Commits:** `git log origin/main <window> --no-merges --format="%h|%ad|%s" --date=short`. Group by the subject's prefix: `lab:` (the Lab publishing results), `inventor:`, `developer:`, `manager:`, `keeper:`, `researcher:`, `ops:`; no prefix = a session of the owner or a cloud session. **Count the `lab:` commits, don't list them.** They are often most of the count (on 2026-10-13, 285 of 430 commits in 3 days): say so in the header rather than letting the total look like progress.
- **Strategy switches (what trades):** `git log origin/main <window> -p --format= -- control/portfolio.yaml | grep -E "^\+.*(enabled: true|pin:|prune:)"`: families switched on, pinned or pruned. Ignore the rest of the diff; most of its lines just move.
- **New files:** `git log origin/main <window> --diff-filter=A --name-only --format= -- strategies/ formations/ ':(exclude)*/archive/*' | sort -u | wc -l`: a count only. Most are harvested drafts and discovery candidates, so never list them; name the ones a History or Last-runs line names.
- **What got finished:** `git log origin/main <window> -p --format= -- TODO.md | grep -E "^\+[0-9]{4}-[0-9]{2}-[0-9]{2} ·"`: the History lines added in the window (the file itself keeps only the 10 newest).
- **Ideas proposed:** `git log origin/main <window> -p --format= -- IDEAS.md | grep -E "^\+### I-"`.
- **Routine runs:** the `Last runs` section of PLAN.md, the lines dated inside the window.
- **The day split:** for a window longer than 3 days, run the History, switches and commit counts once for the window (the week recap), then again with `--since="3 days ago"` and `--since="1 day ago"`. The 1-day set is the last 24 hours; the 3-day set minus it is the two earlier days, which you split by date.

Then read, from the working tree:
- **TODO.md:** Owner's findings, For you, Current, Later (with **Blocked by:**), and the slots in flight: `grep -nE "^#+ .*· (WORKING|STOPPED)" TODO.md` finds the marked headings (the rules at the top of the file also mention these words, so anchor the grep to headings), then read each one's `Status:` or `Stopped:` line.
- **IDEAS.md:** the Open section (the `PROPOSED` items waiting for the owner).
- **PLAN.md:** Goal, Phase 4 target, "Where we stand", Directions (titles), Inventions (titles and their state), For the Inventor / Manager.
- **knowledge/worked.md:** the count of the Proven entries.
- **results/SINCE.md:** the Lab's latest changes and the decisions it left.

Never read `.env` or anything under `data/`. Take numbers only from the reports (results/*.md, results/data/*.csv) as they are written, never from your own arithmetic on trades.

## 3. Write the brief

**Who reads it:** the owner, in the terminal. Plain English, short sentences. TradeLab's own words are fine (R, placebo, 10Y, holdout) but say what a term means in a few words the first time it matters.

**Rules that matter:**
- **Name every task by its title first**, the id in brackets after: `Stop the evolver failing on an archived family (T-xx)`. Never an id alone (CLAUDE.md, start of session, 4).
- **Money in R, not currency.** No account numbers, no money amounts, no e-mail addresses, no secrets.
- **Pick the significant, not the complete.** The 5 to 8 steps that matter most in the window; a commit list is not a brief. Say what came out of a step, not that it happened.
- **Keep the standing sections whole.** For you, the owner's findings, the PROPOSED ideas and the blocked Later items show the current state, whatever the window, because they are what the owner must act on now.
- **Say what is uncertain.** A Lab draft, a number still short of 100 trades, a verdict the Lab hasn't written: label it so.
- **Ideas:** summarise each in English, with its state (PROPOSED, waiting for the owner; or an Inventor's idea still being tested). IDEAS.md is partly in Polish; the brief is in English.
- **Empty is an answer:** if a section has nothing, write "nothing" on one line. Don't drop the section.

**Structure, in this order:**

**Header:** `Sumup · <window as typed> · <start> → <today> · <N> commits (<L> Lab, <M> routines and sessions)`, plus the behind-main line if there is one.

### Long-term direction
Always present. Three to five lines: the goal and the Phase 4 target with the current score (from PLAN.md's line, as written), the "Where we stand" summary, then the current Directions, one line each (title only).

### Week recap
Only when the window is longer than 3 days: 3 to 5 one-line bullets for the whole window, the big steps only, newest first. Leave the section out on a 3-day window.

### Last 24 hours
The focus. The significant steps of the last 24 hours, newest first, 5 to 8 bullets: **title**, time, what came out in a few words. Draw them from the History lines and the routine runs, grouped where it helps (strategies and the Lab, the app and its tools, the routines).

### Day before yesterday, and yesterday
Two short blocks, one per day, newest first: 2 to 4 one-line bullets each, the big steps only. On a 3-day window these are the earlier days of that window. Leave a day out when nothing happened on it, and write "nothing" in its place for a 3-day window.

### Strategies and the Lab
- Proven count and any new proven strategy: the last 24 hours first (knowledge/worked.md), then the window's total.
- What trades on the demo (families `enabled: true` in control/portfolio.yaml).
- What the Lab archived, the last 24 hours first, and whether it reports healthy (the latest routine run says `Lab ok` or `broken: …`).

### Ideas
- The PROPOSED items still open in IDEAS.md (title, one line on what each would give).
- Two or three new ideas from the window (PLAN.md Inventions, For the Inventor).

### In flight
Each `· WORKING` slot with its Status line; each `· STOPPED` task with its `Stopped:` reason. If none, say so.

### Waiting for you (always the last section, never skipped)
This section comes last and is always given in full. It is what blocks the research: the owner's answers unblock the Lab's work. Never shorten it, cut it to fit the screen, or drop a category; write "nothing" on one line for an empty one.

Numbered, so the owner can answer "1 yes":
- **Every For you item in TODO.md:** title and the decision it asks for, one line each. A demo switch ("Switch X on for the demo?") is the Manager's now (MANAGER.md, the demo account); list it only while it still waits in For you, and say so.
- **The owner's findings still open** (TODO.md → Owner's findings), each bullet.
- **Every IDEAS.md item waiting for APPROVED or REJECTED:** title and the decision asked.
- **Every Later item blocked by the owner** (its **Blocked by:** names the owner or the owner's step), with what it waits for. Name the blocked tasks by title, then the id.
- **Research waiting on the owner:** any topic or result the Lab cannot continue without an answer.

**The proposal (the last part of the brief, after the numbered list):** for every numbered item, one line on the best way to clear it, and the owner's options. Write it as a proposal, not a question: the best route, why, and what it costs the owner (usually one reply or one click). Give the cheapest route first. Then offer to do it:
- for each item the agents can do alone (a Manager, Keeper or Developer step, a Sonnet or Haiku task, an edit to TODO.md or IDEAS.md), say which slot would take it and offer to create or start that task;
- for each item only the owner can decide or do (a yes or no on an idea, a key, a step on the PC or the VPS), say exactly what the owner must answer or run, and offer to prepare the rest around it;
- end with one line that tells the owner how to answer ("say `1 yes, 3 do`" or "all"), and wait for that answer. Do not start any of the work: `/sumup` changes no file.

Aim for one screen on a 3-day window. A week adds the week recap and keeps the last 24 hours as the longest part; the two earlier days stay short. Never more bullets because the window is longer. The "Waiting for you" section is the one part never cut to fit: it stays whole, at the end, however long it is.

## Notes

- The brief reads what the Lab already wrote. It doesn't run a Lab check; for a live look at the VPS, the owner uses `tradelab doctor` or `tradelab ops ask`.
- Don't save the brief to a file unless the owner asks.
