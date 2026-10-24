# VPS · 2026-10-24 03:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 38m · restarts 7 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 11h · restarts 0 · CPU 4.3% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 41m · restarts 29 · CPU 0.5% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 29m · restarts 31 · CPU 3.7% · mem 385 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 40m · restarts 7 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 41m · restarts 7 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 1h 40m · restarts 7 · CPU 0.0% · mem 333 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 1d 17h · restarts 0 · CPU 1.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ dea9eeb (code d9829a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 03:58 UTC (0m ago) · HEAD last moved 10-24 03:51 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 03:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 03:55 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-24 03:07 UTC (51m ago), exit 0, 2.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 03:58 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 03:58 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T03:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d9829a8","commit":"dea9eeb","head_moved":"2026-10-24T03:51:52+00:00","last_fetch":"2026-10-24T03:58:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.5,"restarts":7,"service":"analyzer","state":"running","uptime_s":5887},{"commit":null,"cpu_pct":4.34,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":473619},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":29,"service":"dashboard","state":"running","uptime_s":6062},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":473619},{"commit":null,"cpu_pct":3.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":384.8,"restarts":31,"service":"harvester","state":"running","uptime_s":1781},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":6054},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.0,"restarts":7,"service":"lab-sync","state":"running","uptime_s":6095},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":332.7,"restarts":7,"service":"research","state":"running","uptime_s":6046},{"commit":"efc9857b8379","cpu_pct":1.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":149835}],"cron":{"lab_ops":{"at":"2026-10-24T03:58:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T03:55:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-24T03:07:04+00:00","exit":0,"seconds":2.8}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T03:58:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T03:58:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
