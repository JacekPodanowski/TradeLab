# VPS · 2026-10-14 19:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 141 · CPU 53.7% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 0h · restarts 0 · CPU 3.1% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 3d 0h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 9m · restarts 9 · CPU 9.9% · mem 450 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 5h 49m · restarts 28 · CPU 0.8% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 5h 50m · restarts 34 · CPU 0.0% · mem 101 MiB of 256 MiB (39%)
- **research** running · up 5h 49m · restarts 35 · CPU 0.1% · mem 1733 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 16h 25m · restarts 0 · CPU 0.5% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 2486b5d (code 7397f8a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 19:33 UTC (0m ago) · HEAD last moved 10-14 19:28 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 19:33 UTC (0m ago), exit 0, 1.1 s
- lab_watchdog: last 10-14 19:30 UTC (3m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-14 19:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 19:33 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 19:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T19:34:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7397f8a","commit":"2486b5d","head_moved":"2026-10-14T19:28:28+00:00","last_fetch":"2026-10-14T19:33:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":53.66,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.6,"restarts":141,"service":"analyzer","state":"running","uptime_s":96},{"commit":null,"cpu_pct":3.13,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":346571},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":260558},{"commit":null,"cpu_pct":9.91,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":450.5,"restarts":9,"service":"harvester","state":"running","uptime_s":4172},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":28,"service":"lab-api","state":"running","uptime_s":20976},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.0,"restarts":34,"service":"lab-sync","state":"running","uptime_s":21016},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1732.6,"restarts":35,"service":"research","state":"running","uptime_s":20960},{"commit":"a21d6984b525","cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.3,"restarts":0,"service":"trader","state":"running","uptime_s":59139}],"cron":{"lab_ops":{"at":"2026-10-14T19:33:03+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-14T19:30:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-14T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T19:33:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T19:33:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
