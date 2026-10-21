# VPS · 2026-10-21 04:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 57m · restarts 3 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 0m · restarts 16 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 11h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 0m · restarts 0 · CPU 3.1% · mem 501 MiB of 1024 MiB (49%)
- **lab-api** running (healthy) · up 2h 0m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 1m · restarts 4 · CPU 0.1% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 1h 59m · restarts 4 · CPU 104.5% · mem 1670 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 14h 37m · restarts 0 · CPU 0.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 52be3ab (code d1b79a5) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-21 04:22 UTC (0m ago) · HEAD last moved 10-21 04:12 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 04:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 04:20 UTC (2m ago), exit 0, 3.8 s
- trader_autodeploy: last 10-21 04:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 04:22 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 28c4fee4a173 · Lab 28c4fee4a173 · the same

## Research
- ON (default: default on) · queue 71 task(s), about 0.0 h · status 10-21 04:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T04:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"d1b79a5","commit":"52be3ab","head_moved":"2026-10-21T04:12:04+00:00","last_fetch":"2026-10-21T04:22:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":7033},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":215860},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":16,"service":"dashboard","state":"running","uptime_s":7228},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":215860},{"commit":null,"cpu_pct":3.12,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":501.2,"restarts":0,"service":"harvester","state":"running","uptime_s":21651},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":7245},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.2,"restarts":4,"service":"lab-sync","state":"running","uptime_s":7285},{"commit":null,"cpu_pct":104.5,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1670.1,"restarts":4,"service":"research","state":"running","uptime_s":7183},{"commit":"a21d6984b525","cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":52644}],"cron":{"lab_ops":{"at":"2026-10-21T04:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T04:20:06+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-10-21T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":71,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T04:22:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"28c4fee4a173","bundle_pending":null,"lab_bundle":"28c4fee4a173","last_ok":"2026-10-21T04:22:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
