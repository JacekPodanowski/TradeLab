# LAB · 2026-10-06

What the Lab runs, written by lab-sync for cloud sessions (docs/GITHUB.md §3). A cloud session merges into
main; the Lab pulls it within minutes and its workers restart on new src/ by themselves.

- **code:** main @ fc4696a (the last src/ change)
- **workers:** lab-sync d74994b (older: restarts by itself) · research fc4696a · analyzer fc4696a
- **git:** pull on (every 5 min) · publish on (every 15 min) · reload on new code on
- **publishes:** results, Z_Communication, formations, strategies, control/portfolio.yaml, research/inbox
- **research CPU:** backfill 4 backtests side by side (`backfill.workers`) · evolver 4 (`parallel.workers`) · 8 cores
- **last git error:** pull: local changes to PLAN.md, knowledge/algo_footprints.md, knowledge/compendium.md, knowledge/failed.md, knowledge/fx.md would be overwritten by main's new commits; commit or discard them by hand, the Lab continues by itself after
