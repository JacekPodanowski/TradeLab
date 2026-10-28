# VPS · 2026-10-28 12:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 31m · restarts 14 · CPU 0.0% · mem 68 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 32m · restarts 49 · CPU 0.2% · mem 76 MiB of 256 MiB (30%)
- **db** running (healthy) · up 9d 20h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 2h 12m · restarts 3 · CPU 3.1% · mem 481 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 2h 32m · restarts 14 · CPU 0.2% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 2h 33m · restarts 14 · CPU 0.0% · mem 117 MiB of 256 MiB (46%)
- **research** running · up 2h 32m · restarts 14 · CPU 0.0% · mem 710 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 23h · restarts 0 · CPU 3.0% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.8 of 95.8 GB used

## Checkout
- main @ 62e4240 (code 28893fa) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 12:52 UTC (0m ago) · HEAD last moved 10-28 12:40 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 12:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 12:50 UTC (2m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-28 12:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 12:52 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 12:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T12:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"28893fa","commit":"62e4240","head_moved":"2026-10-28T12:40:50+00:00","last_fetch":"2026-10-28T12:52:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":68.3,"restarts":14,"service":"analyzer","state":"running","uptime_s":9113},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":851260},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.2,"restarts":49,"service":"dashboard","state":"running","uptime_s":9162},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.0,"restarts":0,"service":"db","state":"running","uptime_s":851260},{"commit":null,"cpu_pct":3.06,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":481.2,"restarts":3,"service":"harvester","state":"running","uptime_s":7954},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.9,"restarts":14,"service":"lab-api","state":"running","uptime_s":9145},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":117.2,"restarts":14,"service":"lab-sync","state":"running","uptime_s":9193},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":709.9,"restarts":14,"service":"research","state":"running","uptime_s":9161},{"commit":"efc9857b8379","cpu_pct":3.04,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.4,"restarts":0,"service":"trader","state":"running","uptime_s":170726}],"cron":{"lab_ops":{"at":"2026-10-28T12:52:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T12:50:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-28T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T12:52:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T12:52:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
