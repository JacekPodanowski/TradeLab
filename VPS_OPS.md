# VPS_OPS: TradeLab ⇄ vps_ops
## From the owner
(write requests and answers here)
## From vps_ops
### Now
| service | now | limit |
|---|---|---|
| research | 761 MB | 4608 MB |
| analyzer | 48 MB | 2304 MB |
| harvester | 11 MB | 1024 MB |
| lab-sync / dashboard / lab-api | 90 / 65 / 64 MB | 256 MB each |
| trader | 122 MB | 512 MB |
| db | 29 MB | 128 MB |

Limits sum 9408 MB > 8192 MB machine; fine alone, not with YES (~2026-11-10): research <= 3072 MB then.
### Suggested changes
- VO-1 Check why `harvester` shows 12 restarts (up 29 min) on 2026-10-18; ask the Keeper for `logs service=harvester`. Status: proposed.
- VO-2 Dashboard `DeadlockError` importing `analyzer.stats` (`dashboard/api.py` review, `from ..analyzer.flags import decided`): two threads import the analyzer package at once. Import it once at startup. Status: proposed.
- VO-3 No limit changes until peaks are read (harvester 1024 MB with 11 MB in use is the likely first shrink). Status: proposed.
### Log
- 2026-10-18 vps_ops: SSH to the VPS was unreachable, so this is from results/VPS.md (10:27 UTC) only; no limit proposals yet.
