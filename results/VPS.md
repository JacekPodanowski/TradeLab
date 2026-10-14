# VPS · 2026-10-14 21:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 194 · CPU 72.9% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 3d 2h · restarts 0 · CPU 2.6% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 58m · restarts 10 · CPU 15.4% · mem 434 MiB of 1024 MiB (42%)
- **lab-api** running (healthy) · up 7h 38m · restarts 28 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 39m · restarts 34 · CPU 3.9% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 7h 38m · restarts 35 · CPU 0.1% · mem 1742 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 18h 14m · restarts 0 · CPU 0.3% · mem 106 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ e4132c0 (code 7397f8a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 21:22 UTC (0m ago) · HEAD last moved 10-14 21:18 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 21:22 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-14 21:20 UTC (2m ago), exit 0, 4.3 s
- trader_autodeploy: last 10-14 21:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 21:22 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 21:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T21:23:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7397f8a","commit":"e4132c0","head_moved":"2026-10-14T21:18:11+00:00","last_fetch":"2026-10-14T21:22:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":72.88,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.6,"restarts":194,"service":"analyzer","state":"running","uptime_s":99},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":353112},{"commit":null,"cpu_pct":2.61,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.1,"restarts":0,"service":"db","state":"running","uptime_s":267099},{"commit":null,"cpu_pct":15.45,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":433.9,"restarts":10,"service":"harvester","state":"running","uptime_s":3507},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":28,"service":"lab-api","state":"running","uptime_s":27518},{"commit":null,"cpu_pct":3.91,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.4,"restarts":34,"service":"lab-sync","state":"running","uptime_s":27557},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1741.8,"restarts":35,"service":"research","state":"running","uptime_s":27502},{"commit":"a21d6984b525","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":106.0,"restarts":0,"service":"trader","state":"running","uptime_s":65681}],"cron":{"lab_ops":{"at":"2026-10-14T21:22:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-14T21:20:06+00:00","exit":0,"seconds":4.3},"trader_autodeploy":{"at":"2026-10-14T21:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T21:22:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T21:22:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
