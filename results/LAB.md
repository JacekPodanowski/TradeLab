# LAB · 2026-10-01

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ 7f6ab3c (the last src/ change)
- **workers:** lab-sync 7f6ab3c · research 804dc55 (older: restarts by itself) · analyzer 804dc55 (older: restarts by itself)
- **git:** pull on (every 5 min) · publish on (every 60 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml
- **research CPU:** backfill 4 backtests side by side (`backfill.workers`) · evolver 4 (`parallel.workers`) · 8 cores
- **last git error:** none
