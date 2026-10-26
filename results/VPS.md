# VPS · 2026-10-26 10:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11m · restarts 13 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 12m · restarts 35 · CPU 0.2% · mem 66 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 18h · restarts 0 · CPU 2.7% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 26m · restarts 110 · CPU 124.6% · mem 431 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 12m · restarts 13 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 12m · restarts 13 · CPU 35.5% · mem 92 MiB of 256 MiB (36%)
- **research** running · up 11m · restarts 13 · CPU 0.0% · mem 196 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 4d 0h · restarts 0 · CPU 5.4% · mem 218 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 27.1 of 95.8 GB used

## Checkout
- main @ 8ced7af (code b8b04b4) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-26 10:42 UTC (-1m ago) · HEAD last moved 10-26 10:29 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 10:41 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-26 10:40 UTC (2m ago), exit 0, 3.2 s
- trader_autodeploy: last 10-26 10:07 UTC (35m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 10:42 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 10:40 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T10:42:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"b8b04b4","commit":"8ced7af","head_moved":"2026-10-26T10:29:26+00:00","last_fetch":"2026-10-26T10:42:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":671},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":670601},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.0,"restarts":35,"service":"dashboard","state":"running","uptime_s":745},{"commit":null,"cpu_pct":2.69,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.5,"restarts":0,"service":"db","state":"running","uptime_s":670601},{"commit":null,"cpu_pct":124.63,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":431.3,"restarts":110,"service":"harvester","state":"running","uptime_s":1599},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":735},{"commit":null,"cpu_pct":35.49,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.4,"restarts":13,"service":"lab-sync","state":"running","uptime_s":768},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":196.3,"restarts":13,"service":"research","state":"running","uptime_s":714},{"commit":"efc9857b8379","cpu_pct":5.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":217.7,"restarts":0,"service":"trader","state":"running","uptime_s":346817}],"cron":{"lab_ops":{"at":"2026-10-26T10:41:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-26T10:40:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-10-26T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":27.1},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T10:40:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T10:42:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
