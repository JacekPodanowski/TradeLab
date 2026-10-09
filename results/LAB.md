# LAB · 2026-10-09

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ ae46939 (the last src/ change)
- **workers:** lab-sync 8b56b66 (older: restarts by itself) · research ae46939 · analyzer ae46939 · dashboard ae46939
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox, knowledge, control/jobs, research/archive_watch.json, research/intake.jsonl
- **research CPU:** at most **6 of the PC's 8 cores** for all research (`research.cores`): 6 workers under one scheduler; cores 1-4 serve their lanes first (backtests, formations, evolver, knowledge), the rest take the task that has waited longest; asleep, the workers end
- **research queue:** about under 1 hour of work left at the measured speed (all cores)
- **last git error:** pull: the checked-out branch is 'HEAD', not 'main'; skipped until you switch back
