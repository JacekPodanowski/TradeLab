# VPS · 2026-10-20 03:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 29m · restarts 5 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 1d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 29m · restarts 10 · CPU 2.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 11h · restarts 0 · CPU 7.1% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 1d 2h · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 29m · restarts 5 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 30m · restarts 5 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 29m · restarts 5 · CPU 105.7% · mem 923 MiB of 5632 MiB (16%)
- **trader** running (healthy) · up 15h 39m · restarts 0 · CPU 26.8% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ 4225be5 (code de7b5ee) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-20 03:49 UTC (0m ago) · HEAD last moved 10-20 03:38 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer de7b5ee · dashboard de7b5ee · lab-api de7b5ee · lab-sync de7b5ee · research de7b5ee · trader a21d698 · main's code de7b5ee

## Cron
- lab_ops: last 10-20 03:49 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-20 03:50 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-20 03:07 UTC (42m ago), exit 0, 3.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 03:49 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader ae746abe9d2a · Lab ae746abe9d2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 03:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T03:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"de7b5ee","commit":"4225be5","head_moved":"2026-10-20T03:38:11+00:00","last_fetch":"2026-10-20T03:49:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"de7b5ee","dashboard":"de7b5ee","lab-api":"de7b5ee","lab-sync":"de7b5ee","research":"de7b5ee","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":5353},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":127479},{"commit":null,"cpu_pct":2.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":10,"service":"dashboard","state":"running","uptime_s":5367},{"commit":null,"cpu_pct":7.12,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":127479},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.5,"restarts":10,"service":"harvester","state":"running","uptime_s":94420},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":5382},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.9,"restarts":5,"service":"lab-sync","state":"running","uptime_s":5416},{"commit":null,"cpu_pct":105.68,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":922.7,"restarts":5,"service":"research","state":"running","uptime_s":5355},{"commit":"a21d6984b525","cpu_pct":26.83,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.0,"restarts":0,"service":"trader","state":"running","uptime_s":56367}],"cron":{"lab_ops":{"at":"2026-10-20T03:49:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-20T03:50:02+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-20T03:07:04+00:00","exit":0,"seconds":3.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T03:49:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ae746abe9d2a","bundle_pending":null,"lab_bundle":"ae746abe9d2a","last_ok":"2026-10-20T03:49:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
