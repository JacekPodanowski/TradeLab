# VPS · 2026-10-20 05:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 5m · restarts 5 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 1d 13h · restarts 0 · CPU 3.8% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 5m · restarts 10 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 13h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 3h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 3h 5m · restarts 5 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 3h 6m · restarts 5 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 3h 5m · restarts 5 · CPU 0.0% · mem 576 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 17h 15m · restarts 0 · CPU 0.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ 3ceb2df (code de7b5ee) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 05:25 UTC (0m ago) · HEAD last moved 10-20 05:12 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer de7b5ee · dashboard de7b5ee · lab-api de7b5ee · lab-sync de7b5ee · research de7b5ee · trader a21d698 · main's code de7b5ee

## Cron
- lab_ops: last 10-20 05:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 05:25 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-20 05:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 05:25 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader ae746abe9d2a · Lab ae746abe9d2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 05:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T05:26:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"de7b5ee","commit":"3ceb2df","head_moved":"2026-10-20T05:12:18+00:00","last_fetch":"2026-10-20T05:25:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"de7b5ee","dashboard":"de7b5ee","lab-api":"de7b5ee","lab-sync":"de7b5ee","research":"de7b5ee","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":77.6,"restarts":5,"service":"analyzer","state":"running","uptime_s":11112},{"commit":null,"cpu_pct":3.78,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":133239},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":10,"service":"dashboard","state":"running","uptime_s":11126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":133239},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":100179},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":5,"service":"lab-api","state":"running","uptime_s":11141},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.9,"restarts":5,"service":"lab-sync","state":"running","uptime_s":11175},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":576.1,"restarts":5,"service":"research","state":"running","uptime_s":11114},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.3,"restarts":0,"service":"trader","state":"running","uptime_s":62126}],"cron":{"lab_ops":{"at":"2026-10-20T05:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T05:25:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-20T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T05:25:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ae746abe9d2a","bundle_pending":null,"lab_bundle":"ae746abe9d2a","last_ok":"2026-10-20T05:25:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
