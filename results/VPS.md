# VPS · 2026-10-24 06:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 20m · restarts 7 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 23m · restarts 29 · CPU 0.2% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 5d 14h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (29%)
- **harvester** running · up 26m · restarts 36 · CPU 11.5% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 4h 22m · restarts 7 · CPU 1.1% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 23m · restarts 7 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 4h 22m · restarts 7 · CPU 118.0% · mem 397 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 1.5% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ 0cc6703 (code d9829a8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 06:41 UTC (0m ago) · HEAD last moved 10-24 06:29 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 06:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 06:40 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-24 06:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 06:40 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 06:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T06:41:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"d9829a8","commit":"0cc6703","head_moved":"2026-10-24T06:29:27+00:00","last_fetch":"2026-10-24T06:41:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":15606},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":483339},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":29,"service":"dashboard","state":"running","uptime_s":15782},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.5,"restarts":0,"service":"db","state":"running","uptime_s":483339},{"commit":null,"cpu_pct":11.47,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.3,"restarts":36,"service":"harvester","state":"running","uptime_s":1590},{"commit":null,"cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":15774},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.2,"restarts":7,"service":"lab-sync","state":"running","uptime_s":15815},{"commit":null,"cpu_pct":117.95,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":396.7,"restarts":7,"service":"research","state":"running","uptime_s":15766},{"commit":"efc9857b8379","cpu_pct":1.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":159554}],"cron":{"lab_ops":{"at":"2026-10-24T06:40:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T06:40:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-24T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T06:40:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T06:40:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
