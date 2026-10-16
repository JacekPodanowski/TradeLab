# VPS · 2026-10-16 00:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 34m · restarts 7 · CPU 0.0% · mem 552 MiB of 1536 MiB (36%)
- **autoheal** running (healthy) · up 5d 5h · restarts 0 · CPU 20.5% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 56m · restarts 1 · CPU 99.5% · mem 536 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 10h 34m · restarts 7 · CPU 1.4% · mem 25 MiB of 256 MiB (10%)
- **lab-sync** running · up 10h 34m · restarts 7 · CPU 0.4% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 10h 33m · restarts 7 · CPU 0.1% · mem 413 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 13h 2m · restarts 0 · CPU 0.4% · mem 53 MiB of 256 MiB (21%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ cade4e0 (code 04bd815) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 00:20 UTC (0m ago) · HEAD last moved 10-16 00:18 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-16 00:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 00:20 UTC (0m ago), exit 0, 4.5 s
- trader_autodeploy: last 10-16 00:07 UTC (13m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 00:20 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader e038035cc687 · Lab e038035cc687 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 00:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T00:21:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"04bd815","commit":"cade4e0","head_moved":"2026-10-16T00:18:27+00:00","last_fetch":"2026-10-16T00:20:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":551.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":38056},{"commit":null,"cpu_pct":20.46,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":450192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":364179},{"commit":null,"cpu_pct":99.48,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":536.5,"restarts":1,"service":"harvester","state":"running","uptime_s":3406},{"commit":null,"cpu_pct":1.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":24.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":38055},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":38059},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":413.1,"restarts":7,"service":"research","state":"running","uptime_s":37998},{"commit":"a21d6984b525","cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":53.3,"restarts":0,"service":"trader","state":"running","uptime_s":46973}],"cron":{"lab_ops":{"at":"2026-10-16T00:20:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T00:20:06+00:00","exit":0,"seconds":4.5},"trader_autodeploy":{"at":"2026-10-16T00:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T00:20:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e038035cc687","bundle_pending":null,"lab_bundle":"e038035cc687","last_ok":"2026-10-16T00:20:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
