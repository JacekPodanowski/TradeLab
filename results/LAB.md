# LAB · 2026-10-06

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ e327ff5 (the last src/ change)
- **workers:** lab-sync e327ff5 · research e327ff5 · analyzer e327ff5
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox
- **research CPU:** backfill 4 backtests side by side (`backfill.workers`) · evolver 4 (`parallel.workers`) · 8 cores
- **last git error:** push aside: the Lab's commit 41f3af9 conflicts with main; fix by hand
