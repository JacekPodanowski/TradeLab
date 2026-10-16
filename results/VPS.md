# VPS · 2026-10-16 01:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 9 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 6h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 2h 13m · restarts 1 · CPU 0.0% · mem 108 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 21m · restarts 9 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 9 · CPU 103.3% · mem 96 MiB of 256 MiB (37%)
- **research** running · up 19m · restarts 9 · CPU 322.9% · mem 4140 MiB of 5632 MiB (74%)
- **trader** running (healthy) · up 14h 19m · restarts 0 · CPU 1.7% · mem 95 MiB of 256 MiB (37%)

## Disk
- data/: 5.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 5881178 (code 06bbd01) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-16 01:37 UTC (1m ago) · HEAD last moved 10-16 01:32 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 01:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 01:35 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-16 01:07 UTC (30m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 01:38 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 78a2255c5d91 · Lab 75284a89129d · **DIFFERENT**

## Research
- ON (default: default on) · queue 195 task(s), about 0.1 h · status 10-16 01:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T01:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"06bbd01","commit":"5881178","head_moved":"2026-10-16T01:32:49+00:00","last_fetch":"2026-10-16T01:37:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":9,"service":"analyzer","state":"running","uptime_s":1279},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":454812},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.6,"restarts":0,"service":"db","state":"running","uptime_s":368799},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":108.1,"restarts":1,"service":"harvester","state":"running","uptime_s":8027},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":1282},{"commit":null,"cpu_pct":103.35,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":95.5,"restarts":9,"service":"lab-sync","state":"running","uptime_s":1282},{"commit":null,"cpu_pct":322.87,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":4140.0,"restarts":9,"service":"research","state":"running","uptime_s":1195},{"commit":"a21d6984b525","cpu_pct":1.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.8,"restarts":0,"service":"trader","state":"running","uptime_s":51593}],"cron":{"lab_ops":{"at":"2026-10-16T01:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T01:35:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-16T01:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":5.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":195,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T01:38:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"78a2255c5d91","bundle_pending":null,"lab_bundle":"75284a89129d","last_ok":"2026-10-16T01:38:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
