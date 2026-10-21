# VPS · 2026-10-21 11:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 56m · restarts 4 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 18h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 56m · restarts 17 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 18h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 48m · restarts 0 · CPU 2.1% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 55m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 56m · restarts 5 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 3h 56m · restarts 5 · CPU 103.7% · mem 310 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 21h 26m · restarts 0 · CPU 0.6% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 169b88f (code d7bf65a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 11:11 UTC (0m ago) · HEAD last moved 10-21 10:56 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer d7bf65a · dashboard d7bf65a · lab-api d7bf65a · lab-sync d7bf65a · research d7bf65a · trader a21d698 · main's code d7bf65a

## Cron
- lab_ops: last 10-21 11:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 11:10 UTC (1m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-21 11:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 11:11 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 11:10 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T11:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d7bf65a","commit":"169b88f","head_moved":"2026-10-21T10:56:27+00:00","last_fetch":"2026-10-21T11:11:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d7bf65a","dashboard":"d7bf65a","lab-api":"d7bf65a","lab-sync":"d7bf65a","research":"d7bf65a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.5,"restarts":4,"service":"analyzer","state":"running","uptime_s":14175},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":240399},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":17,"service":"dashboard","state":"running","uptime_s":14176},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":240399},{"commit":null,"cpu_pct":2.12,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.8,"restarts":0,"service":"harvester","state":"running","uptime_s":2929},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":14132},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.6,"restarts":5,"service":"lab-sync","state":"running","uptime_s":14191},{"commit":null,"cpu_pct":103.68,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":310.2,"restarts":5,"service":"research","state":"running","uptime_s":14181},{"commit":"a21d6984b525","cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.2,"restarts":0,"service":"trader","state":"running","uptime_s":77183}],"cron":{"lab_ops":{"at":"2026-10-21T11:11:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T11:10:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-21T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T11:10:30+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T11:11:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
