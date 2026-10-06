# LAB · 2026-10-06

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ f41bcb9 (the last src/ change)
- **workers:** lab-sync f41bcb9 · research f41bcb9 · analyzer f41bcb9 · dashboard f41bcb9
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox, knowledge
- **research CPU:** at most **6 of the PC's 8 cores** for all research (`research.cores`): 6 workers under one scheduler; cores 1-4 serve their lanes first (backtests, formations, evolver, knowledge), the rest take the task that has waited longest; asleep, the workers end
- **last git error:** none
