# TradeLab v1: an agent-driven development experiment

An archive of the first TradeLab: a trading research lab built and run almost entirely by scheduled AI agents.
It is no longer developed. The active work is TradeLab v2.

==================================================

**Status: archived, read-only.**
The code, the agents' prompts and their daily reports are kept as they were on 2026-12-19.
Nothing here trades. The broker was always a demo account.

## The question

Can a team of AI agents, each on a schedule and with one job, run a trading research lab by itself?
Not one chat session with a human steering, but routines that wake up, read what the last one left, do their part and go back to sleep.

The owner set the goal and read the reports. The agents wrote the plans, the code, the tests and the research notes, and committed them to this repo.

## How it was built

Two parts, kept apart on purpose:

- The **Trader**: a small trading bot for cTrader brokers, run on a VPS against a demo account. It trades, journals every decision and answers when asked.
- The **Lab**: the research side. It collects the Trader's journal, backtests on years of price history, runs placebo and cost tests, and evolves strategy versions step by step.

Python did the counting, the testing and the statistics.
The agents only decided: what to test next, what to build, what to archive.
That rule (Python works, AI decides) kept the token use low and the results checkable.

The agents were Claude routines, each with a prompt file in this repo:

- The **Inventor** planned. Once a night it read the Lab's answers and wrote the day plan: a few bets, each with the test that would kill it.
- The **Executor** built the plan several times a day: strategy files, jobs, small decisions.
- The **Developer** took the hard builds, one a run, finished and tested.
- The **Keeper** looked after the health of the Lab and did the small chores.

Free web-research agents ran on the side, and wrote proposals that the Lab tested before anyone trusted them.
Every agent wrote a short entry in `RAPORT.md` at the end of its run, and the owner read that instead of the code.

Start with [OVERVIEW.md](OVERVIEW.md) for the architecture and [docs/AI_TEAM.md](docs/AI_TEAM.md) for the team.

## What worked

- **Roles with one job each.** Planning and building in separate agents gave fewer half-finished bets than one agent doing both.
- **Think once, build many times.** The Lab answered a test in a few hours, so the speed came from reading answers often, not from thinking longer.
- **Python as the judge.** Placebo tests, cost stress and confidence intervals were code, not opinion. The agents could not talk a weak strategy into looking good.
- **Plain files as memory.** Plans, reports, prompts and the knowledge base were Markdown and YAML in git. Any agent could pick up where another stopped.
- **Rules written down after every mistake.** `CLAUDE.md` grew into the team's handbook.

## What did not

- **Most ideas died.** The honest result of the Lab is that very few strategies survived honest testing. That is the point of the tests, but it is not a product.
- **Agents drift.** Without a strict report format and a checker, entries grew long and the plans grew stale. Several rules exist only to fight that.
- **Cost and quota.** Many scheduled runs a day need a budget, a stop rule and a queue. Free research models were slow and uneven.
- **Too many moving parts.** Close to ten Docker services, a panel, a mailbox repo, a PC helper node. Each was reasonable, together they were heavy to keep healthy.
- **Overfitting is a constant pull.** An agent rewarded for finding an edge will find one. The gates helped, but they had to keep getting stricter.

## What came next

TradeLab v2 starts from these lessons: fewer parts, a smaller loop, and the judge built in first.
This repo stays as the record of how far the agent-driven approach got and where it started to cost more than it gave.

## Reading the repo

- `CLAUDE.md`, `INVENTOR.md`, `EXECUTOR.md`, `DEVELOPER.md`, `KEEPER.md`: the agents' instructions.
- `RAPORT.md`, `PLAN.md`, `TODO.md`: what the agents did and planned.
- `src/tradelab/`: the Trader and the Lab, in Python.
- `strategies/`, `formations/`, `knowledge/`: the strategy library and the research notes.
- `docs/`: design documents.

No credentials are included. The configuration template `.env.example` has variable names only.
This is research code from a demo account and not financial advice.
