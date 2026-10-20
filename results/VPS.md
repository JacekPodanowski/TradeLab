# VPS · 2026-10-20 02:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 5 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9m · restarts 10 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 10h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 0h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 9m · restarts 5 · CPU 37.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 5 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 9m · restarts 5 · CPU 118.9% · mem 158 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 14h 19m · restarts 0 · CPU 21.5% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 837676c (code de7b5ee) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-20 02:29 UTC (0m ago) · HEAD last moved 10-20 02:24 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer de7b5ee · dashboard de7b5ee · lab-api de7b5ee · lab-sync de7b5ee · research de7b5ee · trader a21d698 · main's code de7b5ee

## Cron
- lab_ops: last 10-20 02:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 02:30 UTC (-1m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-20 02:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 02:29 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader ae746abe9d2a · Lab ae746abe9d2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 02:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T02:30:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"de7b5ee","commit":"837676c","head_moved":"2026-10-20T02:24:07+00:00","last_fetch":"2026-10-20T02:29:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"de7b5ee","dashboard":"de7b5ee","lab-api":"de7b5ee","lab-sync":"de7b5ee","research":"de7b5ee","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":553},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":122680},{"commit":null,"cpu_pct":0.17,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":10,"service":"dashboard","state":"running","uptime_s":567},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":122680},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":89621},{"commit":null,"cpu_pct":37.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":5,"service":"lab-api","state":"running","uptime_s":583},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.8,"restarts":5,"service":"lab-sync","state":"running","uptime_s":617},{"commit":null,"cpu_pct":118.94,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":158.0,"restarts":5,"service":"research","state":"running","uptime_s":556},{"commit":"a21d6984b525","cpu_pct":21.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.5,"restarts":0,"service":"trader","state":"running","uptime_s":51567}],"cron":{"lab_ops":{"at":"2026-10-20T02:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T02:30:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-20T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T02:29:29+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ae746abe9d2a","bundle_pending":null,"lab_bundle":"ae746abe9d2a","last_ok":"2026-10-20T02:29:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
