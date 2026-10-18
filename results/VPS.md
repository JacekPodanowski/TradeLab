# VPS · 2026-10-18 02:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 42m · restarts 1 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 6h · restarts 0 · CPU 5.7% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 42m · restarts 1 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 5h 15m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 17m · restarts 4 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 43m · restarts 1 · CPU 0.8% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 1 · CPU 0.0% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 41m · restarts 1 · CPU 105.3% · mem 1560 MiB of 4608 MiB (34%)
- **trader** running (healthy) · up 5h 10m · restarts 0 · CPU 0.6% · mem 194 MiB of 256 MiB (76%)

## Disk
- data/: 6.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 0d99057 (code 18b8892) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-18 02:02 UTC (0m ago) · HEAD last moved 10-18 01:51 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 02:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 02:00 UTC (2m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-18 01:07 UTC (55m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 02:02 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 02:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T02:03:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"18b8892","commit":"0d99057","head_moved":"2026-10-18T01:51:20+00:00","last_fetch":"2026-10-18T02:02:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":2534},{"commit":null,"cpu_pct":5.66,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":629111},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":1,"service":"dashboard","state":"running","uptime_s":2557},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":18905},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":4,"service":"harvester","state":"running","uptime_s":1065},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":1,"service":"lab-api","state":"running","uptime_s":2583},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.5,"restarts":1,"service":"lab-sync","state":"running","uptime_s":2600},{"commit":null,"cpu_pct":105.27,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1559.6,"restarts":1,"service":"research","state":"running","uptime_s":2518},{"commit":"a21d6984b525","cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":194.5,"restarts":0,"service":"trader","state":"running","uptime_s":18615}],"cron":{"lab_ops":{"at":"2026-10-18T02:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T02:00:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-18T01:07:05+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T02:02:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T02:02:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
