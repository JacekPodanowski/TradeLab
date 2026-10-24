# VPS · 2026-10-24 07:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 42m · restarts 7 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 45m · restarts 29 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 5d 14h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (29%)
- **harvester** running · up 18m · restarts 37 · CPU 11.8% · mem 379 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 4h 44m · restarts 7 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 45m · restarts 7 · CPU 12.5% · mem 119 MiB of 256 MiB (46%)
- **research** running · up 4h 44m · restarts 7 · CPU 0.0% · mem 377 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 0.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ 85ef7bc (code d9829a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 07:03 UTC (-1m ago) · HEAD last moved 10-24 07:00 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 07:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 07:00 UTC (2m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-24 06:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 07:03 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 07:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T07:03:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d9829a8","commit":"85ef7bc","head_moved":"2026-10-24T07:00:57+00:00","last_fetch":"2026-10-24T07:03:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":16927},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":484659},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.2,"restarts":29,"service":"dashboard","state":"running","uptime_s":17102},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.5,"restarts":0,"service":"db","state":"running","uptime_s":484659},{"commit":null,"cpu_pct":11.84,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":378.7,"restarts":37,"service":"harvester","state":"running","uptime_s":1108},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":17094},{"commit":null,"cpu_pct":12.49,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.0,"restarts":7,"service":"lab-sync","state":"running","uptime_s":17135},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":377.2,"restarts":7,"service":"research","state":"running","uptime_s":17086},{"commit":"efc9857b8379","cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":160875}],"cron":{"lab_ops":{"at":"2026-10-24T07:02:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T07:00:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-24T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T07:02:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T07:03:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
