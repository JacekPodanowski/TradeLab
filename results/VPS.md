# VPS · 2026-10-29 21:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22h 44m · restarts 15 · CPU 0.0% · mem 99 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 11d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22h 47m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 11d 4h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 20m · restarts 9 · CPU 7.7% · mem 385 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 22h 48m · restarts 15 · CPU 0.5% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 22h 48m · restarts 15 · CPU 0.0% · mem 170 MiB of 320 MiB (53%)
- **research** running · up 22h 47m · restarts 15 · CPU 0.0% · mem 642 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 0.9% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.1 of 95.8 GB used

## Checkout
- main @ 98963c2 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-29 21:02 UTC (0m ago) · HEAD last moved 10-29 20:57 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 21:02 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 21:00 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-29 20:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 21:02 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 21:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T21:03:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"98963c2","head_moved":"2026-10-29T20:57:28+00:00","last_fetch":"2026-10-29T21:02:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":99.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":81891},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":967058},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":82067},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.1,"restarts":0,"service":"db","state":"running","uptime_s":967058},{"commit":null,"cpu_pct":7.65,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":385.4,"restarts":9,"service":"harvester","state":"running","uptime_s":1232},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.8,"restarts":15,"service":"lab-api","state":"running","uptime_s":82106},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":169.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":82120},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":642.4,"restarts":15,"service":"research","state":"running","uptime_s":82066},{"commit":"efc9857b8379","cpu_pct":0.9,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":286524}],"cron":{"lab_ops":{"at":"2026-10-29T21:02:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T21:00:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-29T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T21:03:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T21:02:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
