# VPS · 2026-10-26 12:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 50m · restarts 13 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 51m · restarts 35 · CPU 0.2% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 19h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 3m · restarts 113 · CPU 4.2% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1h 51m · restarts 13 · CPU 1.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 51m · restarts 13 · CPU 0.0% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 1h 50m · restarts 13 · CPU 0.1% · mem 244 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 4d 1h · restarts 0 · CPU 3.5% · mem 220 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 21ddb5e (code b8b04b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-26 12:20 UTC (0m ago) · HEAD last moved 10-26 12:05 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 12:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 12:20 UTC (0m ago), exit 0, 5.9 s
- trader_autodeploy: last 10-26 12:07 UTC (14m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 12:20 UTC (1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 12:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T12:21:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"b8b04b4","commit":"21ddb5e","head_moved":"2026-10-26T12:05:14+00:00","last_fetch":"2026-10-26T12:20:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":6610},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":676541},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":6685},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.1,"restarts":0,"service":"db","state":"running","uptime_s":676541},{"commit":null,"cpu_pct":4.16,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.0,"restarts":113,"service":"harvester","state":"running","uptime_s":203},{"commit":null,"cpu_pct":1.16,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":6675},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.2,"restarts":13,"service":"lab-sync","state":"running","uptime_s":6708},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":244.4,"restarts":13,"service":"research","state":"running","uptime_s":6653},{"commit":"efc9857b8379","cpu_pct":3.49,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.6,"restarts":0,"service":"trader","state":"running","uptime_s":352756}],"cron":{"lab_ops":{"at":"2026-10-26T12:20:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T12:20:08+00:00","exit":0,"seconds":5.9},"trader_autodeploy":{"at":"2026-10-26T12:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T12:20:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T12:20:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
