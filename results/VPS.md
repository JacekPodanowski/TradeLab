# VPS · 2026-10-18 04:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 57m · restarts 1 · CPU 0.0% · mem 76 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 9h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 2h 57m · restarts 1 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 7h 30m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 31m · restarts 6 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 58m · restarts 1 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 58m · restarts 1 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 2h 57m · restarts 1 · CPU 0.0% · mem 587 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 7h 25m · restarts 0 · CPU 0.3% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 67e03f0 (code 18b8892) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 04:17 UTC (0m ago) · HEAD last moved 10-18 04:12 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 04:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 04:15 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-18 04:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 04:17 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 04:16 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T04:18:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"18b8892","commit":"67e03f0","head_moved":"2026-10-18T04:12:29+00:00","last_fetch":"2026-10-18T04:17:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":75.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":10636},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":637213},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":1,"service":"dashboard","state":"running","uptime_s":10659},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.1,"restarts":0,"service":"db","state":"running","uptime_s":27007},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":6,"service":"harvester","state":"running","uptime_s":1871},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":1,"service":"lab-api","state":"running","uptime_s":10685},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.3,"restarts":1,"service":"lab-sync","state":"running","uptime_s":10702},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":586.9,"restarts":1,"service":"research","state":"running","uptime_s":10620},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":196.6,"restarts":0,"service":"trader","state":"running","uptime_s":26717}],"cron":{"lab_ops":{"at":"2026-10-18T04:17:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T04:15:04+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-18T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T04:16:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T04:17:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
