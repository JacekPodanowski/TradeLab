# VPS · 2026-10-18 04:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 30m · restarts 1 · CPU 0.0% · mem 76 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 9h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3h 30m · restarts 1 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 8h 3m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 2m · restarts 7 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 3h 31m · restarts 1 · CPU 0.3% · mem 65 MiB of 256 MiB (26%)
- **lab-sync** running · up 3h 31m · restarts 1 · CPU 0.0% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 3h 29m · restarts 1 · CPU 0.0% · mem 589 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 7h 58m · restarts 0 · CPU 0.5% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 2dd6166 (code 18b8892) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 04:50 UTC (0m ago) · HEAD last moved 10-18 04:43 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 04:50 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 04:50 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-18 04:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 04:50 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 04:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T04:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"18b8892","commit":"2dd6166","head_moved":"2026-10-18T04:43:52+00:00","last_fetch":"2026-10-18T04:50:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":75.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":12615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":639192},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":1,"service":"dashboard","state":"running","uptime_s":12638},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.1,"restarts":0,"service":"db","state":"running","uptime_s":28985},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.0,"restarts":7,"service":"harvester","state":"running","uptime_s":167},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":1,"service":"lab-api","state":"running","uptime_s":12664},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.1,"restarts":1,"service":"lab-sync","state":"running","uptime_s":12680},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":588.6,"restarts":1,"service":"research","state":"running","uptime_s":12599},{"commit":"a21d6984b525","cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":197.3,"restarts":0,"service":"trader","state":"running","uptime_s":28696}],"cron":{"lab_ops":{"at":"2026-10-18T04:50:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T04:50:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-18T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T04:50:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T04:50:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
