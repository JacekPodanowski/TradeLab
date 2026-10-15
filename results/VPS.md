# VPS · 2026-10-15 00:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 64 · CPU 65.9% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 5h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 2h 0m · restarts 0 · CPU 7.1% · mem 630 MiB of 1024 MiB (62%)
- **lab-api** running (healthy) · up 10h 39m · restarts 28 · CPU 2.8% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 40m · restarts 34 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 10h 39m · restarts 35 · CPU 83.0% · mem 1846 MiB of 5632 MiB (33%)
- **trader** running (healthy) · up 21h 15m · restarts 0 · CPU 44.6% · mem 117 MiB of 256 MiB (46%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 484582b (code 7397f8a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-15 00:23 UTC (0m ago) · HEAD last moved 10-15 00:10 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-15 00:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 00:20 UTC (3m ago), exit 0, 4.3 s
- trader_autodeploy: last 10-15 00:07 UTC (16m ago), exit 0, 4.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 00:23 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 031631a805da · Lab 031631a805da · the same

## Research
- ON (default: default on) · queue 10 task(s), about 0.0 h · status 10-15 00:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T00:24:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7397f8a","commit":"484582b","head_moved":"2026-10-15T00:10:47+00:00","last_fetch":"2026-10-15T00:23:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":65.88,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.7,"restarts":64,"service":"analyzer","state":"running","uptime_s":102},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":363974},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.1,"restarts":0,"service":"db","state":"running","uptime_s":277961},{"commit":null,"cpu_pct":7.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":630.1,"restarts":0,"service":"harvester","state":"running","uptime_s":7252},{"commit":null,"cpu_pct":2.82,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":28,"service":"lab-api","state":"running","uptime_s":38379},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.6,"restarts":34,"service":"lab-sync","state":"running","uptime_s":38419},{"commit":null,"cpu_pct":83.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1846.3,"restarts":35,"service":"research","state":"running","uptime_s":38363},{"commit":"a21d6984b525","cpu_pct":44.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.4,"restarts":0,"service":"trader","state":"running","uptime_s":76542}],"cron":{"lab_ops":{"at":"2026-10-15T00:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T00:20:06+00:00","exit":0,"seconds":4.3},"trader_autodeploy":{"at":"2026-10-15T00:07:05+00:00","exit":0,"seconds":4.6}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":10,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T00:23:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"031631a805da","bundle_pending":null,"lab_bundle":"031631a805da","last_ok":"2026-10-15T00:23:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
