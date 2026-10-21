# VPS · 2026-10-21 03:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 53m · restarts 16 · CPU 45.3% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 4h 53m · restarts 0 · CPU 63.1% · mem 491 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 53m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 4 · CPU 0.0% · mem 97 MiB of 256 MiB (38%)
- **research** running · up 52m · restarts 4 · CPU 114.1% · mem 788 MiB of 5632 MiB (14%)
- **trader** running (healthy) · up 13h 30m · restarts 0 · CPU 4.3% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ cbe0950 (code d1b79a5) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-21 03:15 UTC (0m ago) · HEAD last moved 10-21 03:09 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 03:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 03:15 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-21 03:07 UTC (8m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 03:15 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 541ffc6cba46 · Lab 541ffc6cba46 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 03:15 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T03:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"d1b79a5","commit":"cbe0950","head_moved":"2026-10-21T03:09:04+00:00","last_fetch":"2026-10-21T03:15:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":3014},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":211840},{"commit":null,"cpu_pct":45.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":16,"service":"dashboard","state":"running","uptime_s":3209},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":211840},{"commit":null,"cpu_pct":63.06,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":491.3,"restarts":0,"service":"harvester","state":"running","uptime_s":17631},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":3225},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":3265},{"commit":null,"cpu_pct":114.1,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":788.1,"restarts":4,"service":"research","state":"running","uptime_s":3163},{"commit":"a21d6984b525","cpu_pct":4.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":48625}],"cron":{"lab_ops":{"at":"2026-10-21T03:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T03:15:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-21T03:07:06+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T03:15:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"541ffc6cba46","bundle_pending":null,"lab_bundle":"541ffc6cba46","last_ok":"2026-10-21T03:15:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
