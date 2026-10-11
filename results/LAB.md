# LAB · 2026-10-11

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ e472b86 (the last src/ change)
- **workers:** lab-sync e472b86 · research 702d2f9 (older: restarts by itself) · analyzer 702d2f9 (older: restarts by itself) · dashboard 7d3ab9f (older: restarts by itself) · lab-api 702d2f9 (older: restarts by itself)
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox, knowledge, control/jobs, research/archive_watch.json, research/intake.jsonl
- **research CPU:** at most **6 of the PC's 4 cores** for all research (`research.cores`): 6 workers under one scheduler; cores 1-4 serve their lanes first (backtests, formations, evolver, knowledge), the rest take the task that has waited longest; asleep, the workers end
- **research queue:** empty: the cores are free
- **last git error:** none
