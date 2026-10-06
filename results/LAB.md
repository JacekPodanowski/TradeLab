# LAB · 2026-10-06

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ e327ff5 (the last src/ change)
- **workers:** lab-sync fc4696a (older: restarts by itself) · research fc4696a (older: restarts by itself) · analyzer fc4696a (older: restarts by itself)
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox
- **research CPU:** backfill 4 backtests side by side (`backfill.workers`) · evolver 4 (`parallel.workers`) · 8 cores
- **last git error:** pull: local changes to PLAN.md, TODO.md, docs/AI_TEAM.md, docs/RESEARCH.md, knowledge/algo_footprints.md would be overwritten by main's new commits; commit or discard them by hand, the Lab continues by itself after
