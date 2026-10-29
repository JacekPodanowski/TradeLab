# VPS · 2026-10-29 19:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21h 27m · restarts 15 · CPU 0.0% · mem 100 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 11d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21h 30m · restarts 50 · CPU 0.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 11d 3h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 33m · restarts 8 · CPU 2.0% · mem 397 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 21h 31m · restarts 15 · CPU 0.3% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 21h 31m · restarts 15 · CPU 0.0% · mem 162 MiB of 320 MiB (51%)
- **research** running · up 21h 30m · restarts 15 · CPU 101.0% · mem 641 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 6h · restarts 0 · CPU 2.6% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.1 of 95.8 GB used

## Checkout
- main @ 6ecae66 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-29 19:45 UTC (0m ago) · HEAD last moved 10-29 19:39 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 19:45 UTC (0m ago), exit 0, 1.1 s
- lab_watchdog: last 10-29 19:45 UTC (0m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-29 19:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 19:45 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 19:44 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T19:46:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"6ecae66","head_moved":"2026-10-29T19:39:20+00:00","last_fetch":"2026-10-29T19:45:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":99.5,"restarts":15,"service":"analyzer","state":"running","uptime_s":77271},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":962438},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":77447},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.2,"restarts":0,"service":"db","state":"running","uptime_s":962438},{"commit":null,"cpu_pct":1.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":396.9,"restarts":8,"service":"harvester","state":"running","uptime_s":2023},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":77486},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":161.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":77500},{"commit":null,"cpu_pct":101.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":641.1,"restarts":15,"service":"research","state":"running","uptime_s":77446},{"commit":"efc9857b8379","cpu_pct":2.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.7,"restarts":0,"service":"trader","state":"running","uptime_s":281904}],"cron":{"lab_ops":{"at":"2026-10-29T19:45:02+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-29T19:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-29T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T19:44:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T19:45:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
