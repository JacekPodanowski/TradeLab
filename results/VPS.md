# VPS · 2026-10-20 04:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 40m · restarts 5 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 1d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 40m · restarts 10 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 11h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 1d 2h · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 40m · restarts 5 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 41m · restarts 5 · CPU 0.2% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 40m · restarts 5 · CPU 100.8% · mem 279 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 15h 50m · restarts 0 · CPU 0.6% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ 6af4787 (code de7b5ee) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 04:00 UTC (0m ago) · HEAD last moved 10-20 03:53 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer de7b5ee · dashboard de7b5ee · lab-api de7b5ee · lab-sync de7b5ee · research de7b5ee · trader a21d698 · main's code de7b5ee

## Cron
- lab_ops: last 10-20 04:00 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-20 04:00 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-20 03:07 UTC (53m ago), exit 0, 3.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 04:00 UTC (1m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader ae746abe9d2a · Lab ae746abe9d2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 04:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T04:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"de7b5ee","commit":"6af4787","head_moved":"2026-10-20T03:53:48+00:00","last_fetch":"2026-10-20T04:00:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"de7b5ee","dashboard":"de7b5ee","lab-api":"de7b5ee","lab-sync":"de7b5ee","research":"de7b5ee","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":6012},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":128138},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":10,"service":"dashboard","state":"running","uptime_s":6026},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":128138},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.5,"restarts":10,"service":"harvester","state":"running","uptime_s":95079},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":6041},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.1,"restarts":5,"service":"lab-sync","state":"running","uptime_s":6075},{"commit":null,"cpu_pct":100.84,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":279.4,"restarts":5,"service":"research","state":"running","uptime_s":6014},{"commit":"a21d6984b525","cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":57026}],"cron":{"lab_ops":{"at":"2026-10-20T04:00:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-20T04:00:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-20T03:07:04+00:00","exit":0,"seconds":3.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T04:00:32+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ae746abe9d2a","bundle_pending":null,"lab_bundle":"ae746abe9d2a","last_ok":"2026-10-20T04:00:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
