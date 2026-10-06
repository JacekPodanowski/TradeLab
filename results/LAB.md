# LAB · 2026-10-06

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ dbc3f79 (the last src/ change)
- **workers:** lab-sync dbc3f79 · research dbc3f79 · analyzer dbc3f79
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox, knowledge
- **research CPU:** at most **5 of the PC's 8 cores** for all research (`research.cores`): 4 lanes at once (backtests, formations, evolver, knowledge), 1 core each while working; idle lanes' cores go to a step that can use them (a backfill batch or job up to 4, the evolver up to 4)
- **last git error:** none
