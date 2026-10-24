# VPS · 2026-10-24 05:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 14m · restarts 7 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 17m · restarts 29 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 13h · restarts 0 · CPU 1.6% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 20m · restarts 34 · CPU 3.8% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 3h 16m · restarts 7 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 17m · restarts 7 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 3h 16m · restarts 7 · CPU 0.0% · mem 356 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 19h · restarts 0 · CPU 107.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ aea61e2 (code d9829a8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 05:35 UTC (0m ago) · HEAD last moved 10-24 05:26 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 05:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 05:35 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-24 05:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 05:34 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 05:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T05:35:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d9829a8","commit":"aea61e2","head_moved":"2026-10-24T05:26:38+00:00","last_fetch":"2026-10-24T05:35:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":11647},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":479380},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":29,"service":"dashboard","state":"running","uptime_s":11823},{"commit":null,"cpu_pct":1.57,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":479380},{"commit":null,"cpu_pct":3.83,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.8,"restarts":34,"service":"harvester","state":"running","uptime_s":1235},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":11815},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":124.9,"restarts":7,"service":"lab-sync","state":"running","uptime_s":11856},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":356.3,"restarts":7,"service":"research","state":"running","uptime_s":11807},{"commit":"efc9857b8379","cpu_pct":107.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":155595}],"cron":{"lab_ops":{"at":"2026-10-24T05:34:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T05:35:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-24T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T05:34:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T05:34:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
