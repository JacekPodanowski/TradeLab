# VPS · 2026-10-30 17:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 18h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 0h · restarts 0 · CPU 7.2% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 18h · restarts 50 · CPU 0.4% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 0h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 3m · restarts 21 · CPU 17.4% · mem 411 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 18h · restarts 15 · CPU 5.2% · mem 18 MiB of 192 MiB (10%)
- **lab-sync** running · up 1d 18h · restarts 15 · CPU 0.0% · mem 204 MiB of 320 MiB (64%)
- **research** running · up 1d 18h · restarts 15 · CPU 0.1% · mem 848 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4d 3h · restarts 0 · CPU 5.7% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.5 of 95.8 GB used

## Checkout
- main @ 4d7af08 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 17:11 UTC (0m ago) · HEAD last moved 10-30 17:07 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 17:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 17:10 UTC (1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-30 17:07 UTC (4m ago), exit 0, 5.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 17:11 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 17:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T17:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"4d7af08","head_moved":"2026-10-30T17:07:21+00:00","last_fetch":"2026-10-30T17:11:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":180.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":154431},{"commit":null,"cpu_pct":7.25,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1039599},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":154607},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.0,"restarts":0,"service":"db","state":"running","uptime_s":1039599},{"commit":null,"cpu_pct":17.35,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":411.4,"restarts":21,"service":"harvester","state":"running","uptime_s":195},{"commit":null,"cpu_pct":5.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":154646},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":204.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":154660},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":848.5,"restarts":15,"service":"research","state":"running","uptime_s":154606},{"commit":"efc9857b8379","cpu_pct":5.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":359064}],"cron":{"lab_ops":{"at":"2026-10-30T17:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T17:10:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-30T17:07:07+00:00","exit":0,"seconds":5.4}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T17:11:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T17:11:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
