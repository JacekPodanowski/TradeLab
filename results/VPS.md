# VPS · 2026-10-24 05:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 36m · restarts 7 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 39m · restarts 29 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 13h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 12m · restarts 35 · CPU 3.4% · mem 381 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 3h 38m · restarts 7 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 39m · restarts 7 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 3h 38m · restarts 7 · CPU 0.0% · mem 361 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 1d 19h · restarts 0 · CPU 0.5% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ d7af71b (code d9829a8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 05:56 UTC (0m ago) · HEAD last moved 10-24 05:42 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 05:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 05:55 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-24 05:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 05:56 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 05:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T05:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"d9829a8","commit":"d7af71b","head_moved":"2026-10-24T05:42:20+00:00","last_fetch":"2026-10-24T05:56:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":12967},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":480699},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":29,"service":"dashboard","state":"running","uptime_s":13142},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":480699},{"commit":null,"cpu_pct":3.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":381.0,"restarts":35,"service":"harvester","state":"running","uptime_s":752},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":13134},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.6,"restarts":7,"service":"lab-sync","state":"running","uptime_s":13175},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":361.4,"restarts":7,"service":"research","state":"running","uptime_s":13126},{"commit":"efc9857b8379","cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":156915}],"cron":{"lab_ops":{"at":"2026-10-24T05:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T05:55:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-24T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T05:56:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T05:56:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
