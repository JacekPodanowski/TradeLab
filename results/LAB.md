# LAB · 2026-10-05

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ e5b6dee (the last src/ change)
- **workers:** lab-sync e5b6dee · research e5b6dee · analyzer e5b6dee
- **git:** pull on (every 5 min) · publish on (every 60 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox
- **research CPU:** backfill 4 backtests side by side (`backfill.workers`) · evolver 4 (`parallel.workers`) · 8 cores
- **last git error:** pull: our commits conflict with main's in some files; fix by hand (git pull --rebase), the Lab continues by itself after
