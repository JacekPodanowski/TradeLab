# LAB · 2026-10-18

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ 8ea7925 (the last src/ change)
- **workers:** lab-sync 8ea7925 · research 1eb621b (older: restarts by itself) · analyzer 1eb621b (older: restarts by itself) · dashboard 1eb621b (older: restarts by itself) · lab-api 8ea7925
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, control/sizing.yaml, research/inbox, knowledge, control/jobs, research/archive_watch.json, research/intake.jsonl, research/news
- **research CPU:** at most **6 of the PC's 4 cores** for all research (`research.cores`): 6 workers under one scheduler; cores 1-4 serve their lanes first (backtests, formations, evolver, knowledge), the rest take the task that has waited longest; asleep, the workers end
- **research queue:** all done: about under 1 hour with the PC, under 1 hour VPS only (at the measured speed)
- **last git error:** none
