# VPS · 2026-10-28 18:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 34m · restarts 14 · CPU 0.0% · mem 57 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 35m · restarts 49 · CPU 3.4% · mem 100 MiB of 256 MiB (39%)
- **db** running (healthy) · up 10d 2h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 16m · restarts 6 · CPU 6.0% · mem 410 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 8h 35m · restarts 14 · CPU 0.4% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 8h 36m · restarts 14 · CPU 1.0% · mem 168 MiB of 256 MiB (66%)
- **research** running · up 8h 35m · restarts 14 · CPU 109.7% · mem 1659 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 2d 5h · restarts 0 · CPU 11.6% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.8 of 95.8 GB used

## Checkout
- main @ e2e02a1 (code 28893fa) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-28 18:55 UTC (0m ago) · HEAD last moved 10-28 18:44 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 18:55 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-28 18:55 UTC (1m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-28 18:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 18:55 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 18:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T18:56:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"28893fa","commit":"e2e02a1","head_moved":"2026-10-28T18:44:15+00:00","last_fetch":"2026-10-28T18:55:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":57.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":30892},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":873039},{"commit":null,"cpu_pct":3.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":99.9,"restarts":49,"service":"dashboard","state":"running","uptime_s":30941},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.5,"restarts":0,"service":"db","state":"running","uptime_s":873039},{"commit":null,"cpu_pct":6.01,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":410.1,"restarts":6,"service":"harvester","state":"running","uptime_s":985},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":30924},{"commit":null,"cpu_pct":0.97,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":167.9,"restarts":14,"service":"lab-sync","state":"running","uptime_s":30972},{"commit":null,"cpu_pct":109.74,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1658.9,"restarts":14,"service":"research","state":"running","uptime_s":30940},{"commit":"efc9857b8379","cpu_pct":11.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.6,"restarts":0,"service":"trader","state":"running","uptime_s":192505}],"cron":{"lab_ops":{"at":"2026-10-28T18:55:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-28T18:55:03+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-28T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T18:55:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T18:55:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
