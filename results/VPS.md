# VPS · 2026-10-14 13:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 33 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 18h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 18m · restarts 6 · CPU 10.7% · mem 402 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 9m · restarts 27 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 33 · CPU 0.0% · mem 76 MiB of 256 MiB (30%)
- **research** running · up 9m · restarts 34 · CPU 331.4% · mem 958 MiB of 5632 MiB (17%)
- **trader** running (healthy) · up 10h 34m · restarts 0 · CPU 0.3% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 775d52c (code cd06d5d) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-14 13:42 UTC (0m ago) · HEAD last moved 10-14 13:36 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer cd06d5d · dashboard 7d3ab9f · lab-api cd06d5d · lab-sync cd06d5d · research cd06d5d · trader a21d698 · main's code cd06d5d

## Cron
- lab_ops: last 10-14 13:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 13:40 UTC (2m ago), exit 0, 3.4 s
- trader_autodeploy: last 10-14 13:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 13:42 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 5 task(s), about 0.0 h · status 10-14 13:43 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T13:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"cd06d5d","commit":"775d52c","head_moved":"2026-10-14T13:36:23+00:00","last_fetch":"2026-10-14T13:42:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd06d5d","dashboard":"7d3ab9f","lab-api":"cd06d5d","lab-sync":"cd06d5d","research":"cd06d5d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":33,"service":"analyzer","state":"running","uptime_s":587},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":325512},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.6,"restarts":0,"service":"db","state":"running","uptime_s":239499},{"commit":null,"cpu_pct":10.71,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":402.3,"restarts":6,"service":"harvester","state":"running","uptime_s":4727},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":27,"service":"lab-api","state":"running","uptime_s":583},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":76.4,"restarts":33,"service":"lab-sync","state":"running","uptime_s":601},{"commit":null,"cpu_pct":331.41,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":958.1,"restarts":34,"service":"research","state":"running","uptime_s":551},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.1,"restarts":0,"service":"trader","state":"running","uptime_s":38081}],"cron":{"lab_ops":{"at":"2026-10-14T13:42:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T13:40:04+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-10-14T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":5,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T13:43:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T13:42:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
