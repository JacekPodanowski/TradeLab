# VPS · 2026-10-20 13:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 7 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 54m · restarts 12 · CPU 4.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 20h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 11h · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 54m · restarts 7 · CPU 4.1% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 7 · CPU 0.1% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 53m · restarts 7 · CPU 111.7% · mem 202 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 1.7% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ f37663b (code cd74bd8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 13:10 UTC (0m ago) · HEAD last moved 10-20 13:04 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer cd74bd8 · dashboard cd74bd8 · lab-api cd74bd8 · lab-sync cd74bd8 · research cd74bd8 · trader a21d698 · main's code cd74bd8

## Cron
- lab_ops: last 10-20 13:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 13:10 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-20 13:07 UTC (3m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 13:10 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 13:09 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T13:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"cd74bd8","commit":"f37663b","head_moved":"2026-10-20T13:04:00+00:00","last_fetch":"2026-10-20T13:10:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd74bd8","dashboard":"cd74bd8","lab-api":"cd74bd8","lab-sync":"cd74bd8","research":"cd74bd8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":49.1,"restarts":7,"service":"analyzer","state":"running","uptime_s":3015},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":161139},{"commit":null,"cpu_pct":4.17,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":12,"service":"dashboard","state":"running","uptime_s":3247},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":161139},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.6,"restarts":10,"service":"harvester","state":"running","uptime_s":128080},{"commit":null,"cpu_pct":4.09,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":3259},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":3280},{"commit":null,"cpu_pct":111.72,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":201.8,"restarts":7,"service":"research","state":"running","uptime_s":3198},{"commit":"a21d6984b525","cpu_pct":1.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.9,"restarts":0,"service":"trader","state":"running","uptime_s":90027}],"cron":{"lab_ops":{"at":"2026-10-20T13:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T13:10:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-20T13:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T13:09:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T13:10:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
