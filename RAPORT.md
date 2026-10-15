# RAPORT.md: what each agent did, run by run

Every agent writes one entry at the end of each of its runs, in its own section, **newest first**: the date and UTC
time, then a summary sized to its role: the Inventor, Developer and Researcher 3–5 sentences; the Manager 1–3 short ones; the Keeper `ok` when its run is healthy and nothing needed doing, otherwise one short line (CLAUDE.md, Rules of work 14). `sumup` reads this file and summarises it for the owner. The owner reads this file to see the agents' work at a
glance. Only the agent of a section writes in it; the detail stays in PLAN.md, TODO.md, the review and the journal.

## Audits

The date of the owner's last audit: when the owner reads the brief and clears this file (`/sumup`, the owner's
`clear`), this line is replaced with today's date. Entries dated before it were read.

- Last audit: none yet

## Inventor

- 2026-10-15 12:50 UTC · Read last night's six jobs: supertrend's and ger40's trades earn 2-3x more when entered in a calm volatility regime, and every long-only gold rule lost together in 2020-22 (one bet). Built 4 strategies (supertrend v11 calm-only, tokyo_fix_gotobi v2/v3, the new pension_rebalance_month_end), 2 formations (index daily-break fade, silver following gold) and 6 jobs (the calm gradient, keltner_d1_trend's markets and band, a gold daily-trend gate, the Tokyo hold); the Lab now writes an auto-regime job for each family's best candidate. golden_master v9 and keltner_first_pullback are dead; keltner_d1_trend is promising. Waits for the Lab's backfill and jobs; the gold one-budget idea waits for the owner (TODO For you).

## Developer

## Keeper

## Researcher

## Manager

## Sessions

Owner-driven sessions that changed the repo (CLAUDE.md, Rules of work 14): the date, the model, the summary.

- 2026-10-15 · Session (Opus 5.5): the Developer works in two modes (DEVELOPER.md): with work it builds; with none it invents new tools and keeps three big developments (new subsystems) in IDEAS.md → Big developments for the owner to choose.
- 2026-10-15 · Session (Haiku 5.5): approval rules for the Inventor and the Developer (INVENTOR.md, DEVELOPER.md, "Approvals"); this file and its end-of-run step for every agent.
