# VPS · 2026-10-23 08:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18h 14m · restarts 4 · CPU 0.0% · mem 163 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 18h 18m · restarts 26 · CPU 1.6% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 16h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 1h 10m · restarts 19 · CPU 11.3% · mem 410 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 18h 18m · restarts 4 · CPU 0.5% · mem 19 MiB of 256 MiB (7%)
- **lab-sync** running · up 18h 19m · restarts 4 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 18h 18m · restarts 4 · CPU 164.9% · mem 589 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 22h 8m · restarts 0 · CPU 98.6% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ c9df1a0 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 08:29 UTC (0m ago) · HEAD last moved 10-23 08:17 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 08:29 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-23 08:30 UTC (-1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-23 08:07 UTC (22m ago), exit 0, 4.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 08:29 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 08:28 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T08:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"c9df1a0","head_moved":"2026-10-23T08:17:45+00:00","last_fetch":"2026-10-23T08:29:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":162.9,"restarts":4,"service":"analyzer","state":"running","uptime_s":65649},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":403478},{"commit":null,"cpu_pct":1.63,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.6,"restarts":26,"service":"dashboard","state":"running","uptime_s":65916},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.7,"restarts":0,"service":"db","state":"running","uptime_s":403478},{"commit":null,"cpu_pct":11.27,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":410.1,"restarts":19,"service":"harvester","state":"running","uptime_s":4217},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":65915},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":65947},{"commit":null,"cpu_pct":164.89,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":589.0,"restarts":4,"service":"research","state":"running","uptime_s":65906},{"commit":"efc9857b8379","cpu_pct":98.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":79694}],"cron":{"lab_ops":{"at":"2026-10-23T08:29:01+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-23T08:30:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-23T08:07:06+00:00","exit":0,"seconds":4.7}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T08:28:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T08:29:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
