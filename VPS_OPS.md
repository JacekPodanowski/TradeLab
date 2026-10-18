# VPS_OPS: TradeLab ⇄ vps_ops
## From the owner
## From vps_ops
### Now
No live data on 2026-10-18 (the routine's sandbox cannot reach the VPS over ssh); numbers from results/VPS.md at 10:50 UTC: trader 118/512 MB, db 30/128, research 1233/4608 (109% CPU), analyzer 48/2304, dashboard 65/256, lab-api 62/256, lab-sync 86/256, harvester 11/1024. Disk 23.4/95.8 GB.
### Suggested changes
- VO-1 harvester restarts: 12 restarts in 52 min of uptime while idle at 11 MB. Why: crash/exit loop, not memory. How: Keeper reads `logs service=harvester`. Status: open.
- VO-2 dashboard import deadlock (analyzer.stats, 10:04 UTC, 1x): import the analyzer modules eagerly at dashboard startup so the first requests don't race. Status: open, low.
- VO-3 harvester limit 1024 MB vs ~11 MB used: shrink once the peak is measured (next run with access). Status: open.
### Log
- 2026-10-18 vps_ops (2nd run): still no ssh (sandbox proxy blocks the gate); same numbers, VO-1..3 unchanged, no changes made.
- 2026-10-18 vps_ops: no ssh, report from results/VPS.md; no changes made.
