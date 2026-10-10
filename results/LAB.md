# LAB · 2026-10-10

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ 7262660 (the last src/ change)
- **workers:** lab-sync a85cec8 (older: restarts by itself) · research a85cec8 (older: restarts by itself) · analyzer a85cec8 (older: restarts by itself) · dashboard a85cec8 (older: restarts by itself)
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox, knowledge, control/jobs, research/archive_watch.json, research/intake.jsonl
- **research CPU:** at most **6 of the PC's 8 cores** for all research (`research.cores`): 6 workers under one scheduler; cores 1-4 serve their lanes first (backtests, formations, evolver, knowledge), the rest take the task that has waited longest; asleep, the workers end
- **research queue:** about under 1 hour of work left at the measured speed (all cores)
- **last git error:** pull: our commits conflict with main's in some files; fix by hand (git pull --rebase), the Lab continues by itself after
