# VPS · 2026-10-24 03:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 10h · restarts 0 · CPU 2.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 54m · restarts 29 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 10h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 27m · restarts 29 · CPU 1.8% · mem 438 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 53m · restarts 7 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 7 · CPU 0.0% · mem 95 MiB of 256 MiB (37%)
- **research** running · up 53m · restarts 7 · CPU 0.0% · mem 362 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 1.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 5d7c9f9 (code d9829a8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-24 03:11 UTC (0m ago) · HEAD last moved 10-24 03:04 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 03:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 03:10 UTC (2m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-24 03:07 UTC (4m ago), exit 0, 2.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 03:11 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 03:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T03:12:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"d9829a8","commit":"5d7c9f9","head_moved":"2026-10-24T03:04:40+00:00","last_fetch":"2026-10-24T03:11:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":3067},{"commit":null,"cpu_pct":2.73,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":470799},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":29,"service":"dashboard","state":"running","uptime_s":3243},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.2,"restarts":0,"service":"db","state":"running","uptime_s":470799},{"commit":null,"cpu_pct":1.82,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":438.3,"restarts":29,"service":"harvester","state":"running","uptime_s":1665},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":3235},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.9,"restarts":7,"service":"lab-sync","state":"running","uptime_s":3276},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":362.5,"restarts":7,"service":"research","state":"running","uptime_s":3227},{"commit":"efc9857b8379","cpu_pct":1.21,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":147015}],"cron":{"lab_ops":{"at":"2026-10-24T03:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T03:10:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-24T03:07:04+00:00","exit":0,"seconds":2.8}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T03:11:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T03:11:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
