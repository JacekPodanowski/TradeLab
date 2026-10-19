# VPS · 2026-10-19 15:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 23m · restarts 2 · CPU 0.0% · mem 73 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 23h 33m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 26m · restarts 7 · CPU 19.5% · mem 80 MiB of 256 MiB (31%)
- **db** running (healthy) · up 23h 33m · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 14h 22m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 26m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 27m · restarts 2 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 1h 26m · restarts 2 · CPU 0.0% · mem 237 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 3h 48m · restarts 0 · CPU 0.3% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 645a50b (code a1c9cc5) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 15:58 UTC (0m ago) · HEAD last moved 10-19 15:50 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer a1c9cc5 · dashboard a1c9cc5 · lab-api a1c9cc5 · lab-sync a1c9cc5 · research a1c9cc5 · trader a21d698 · main's code a1c9cc5

## Cron
- lab_ops: last 10-19 15:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 15:55 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-19 15:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 15:58 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader f568bf3b5a2a · Lab f568bf3b5a2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 15:59 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T15:59:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a1c9cc5","commit":"645a50b","head_moved":"2026-10-19T15:50:20+00:00","last_fetch":"2026-10-19T15:58:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a1c9cc5","dashboard":"a1c9cc5","lab-api":"a1c9cc5","lab-sync":"a1c9cc5","research":"a1c9cc5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":72.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":4999},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":84818},{"commit":null,"cpu_pct":19.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":80.3,"restarts":7,"service":"dashboard","state":"running","uptime_s":5213},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.6,"restarts":0,"service":"db","state":"running","uptime_s":84818},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":51759},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":5176},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":5230},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":237.0,"restarts":2,"service":"research","state":"running","uptime_s":5206},{"commit":"a21d6984b525","cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.7,"restarts":0,"service":"trader","state":"running","uptime_s":13706}],"cron":{"lab_ops":{"at":"2026-10-19T15:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T15:55:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-19T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T15:59:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f568bf3b5a2a","bundle_pending":null,"lab_bundle":"f568bf3b5a2a","last_ok":"2026-10-19T15:58:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
