# LAB · 2026-10-07

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ 834cc3a (the last src/ change)
- **workers:** lab-sync 834cc3a · research 9385add (older: restarts by itself) · analyzer 9385add (older: restarts by itself) · dashboard 9385add (older: restarts by itself)
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox, knowledge, control/jobs
- **research CPU:** at most **6 of the PC's 8 cores** for all research (`research.cores`): 6 workers under one scheduler; cores 1-4 serve their lanes first (backtests, formations, evolver, knowledge), the rest take the task that has waited longest; asleep, the workers end
- **last git error:** none
