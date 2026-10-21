# VPS · 2026-10-21 06:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 20m · restarts 3 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 23m · restarts 16 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 14h · restarts 0 · CPU 1.3% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 23m · restarts 0 · CPU 2.4% · mem 464 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 4h 23m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 24m · restarts 4 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 4h 22m · restarts 4 · CPU 0.4% · mem 1184 MiB of 5632 MiB (21%)
- **trader** running (healthy) · up 17h 0m · restarts 0 · CPU 0.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 20bef6e (code d1b79a5) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-21 06:46 UTC (0m ago) · HEAD last moved 10-21 06:33 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 06:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 06:45 UTC (1m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-21 06:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 06:45 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 58f7f0bedd3a · Lab 58f7f0bedd3a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 06:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T06:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"d1b79a5","commit":"20bef6e","head_moved":"2026-10-21T06:33:28+00:00","last_fetch":"2026-10-21T06:46:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":15613},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":224440},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":16,"service":"dashboard","state":"running","uptime_s":15808},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":224440},{"commit":null,"cpu_pct":2.38,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":464.5,"restarts":0,"service":"harvester","state":"running","uptime_s":30231},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":15824},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":15865},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1183.7,"restarts":4,"service":"research","state":"running","uptime_s":15763},{"commit":"a21d6984b525","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.4,"restarts":0,"service":"trader","state":"running","uptime_s":61224}],"cron":{"lab_ops":{"at":"2026-10-21T06:45:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T06:45:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-21T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T06:45:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"58f7f0bedd3a","bundle_pending":null,"lab_bundle":"58f7f0bedd3a","last_ok":"2026-10-21T06:45:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
