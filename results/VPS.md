# VPS · 2026-10-18 03:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 59m · restarts 1 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 8h · restarts 0 · CPU 6.4% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 59m · restarts 1 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6h 32m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 33m · restarts 5 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 0m · restarts 1 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 0m · restarts 1 · CPU 101.7% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 1h 59m · restarts 1 · CPU 0.3% · mem 578 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 6h 27m · restarts 0 · CPU 1.2% · mem 195 MiB of 256 MiB (76%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 32f7536 (code 18b8892) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 03:19 UTC (0m ago) · HEAD last moved 10-18 03:09 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 03:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 03:20 UTC (0m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-18 03:07 UTC (13m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 03:20 UTC (-1m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 03:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T03:20:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"18b8892","commit":"32f7536","head_moved":"2026-10-18T03:09:41+00:00","last_fetch":"2026-10-18T03:19:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":7158},{"commit":null,"cpu_pct":6.4,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":633735},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":1,"service":"dashboard","state":"running","uptime_s":7181},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.4,"restarts":0,"service":"db","state":"running","uptime_s":23528},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":5,"service":"harvester","state":"running","uptime_s":2011},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":1,"service":"lab-api","state":"running","uptime_s":7207},{"commit":null,"cpu_pct":101.7,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.1,"restarts":1,"service":"lab-sync","state":"running","uptime_s":7223},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":578.4,"restarts":1,"service":"research","state":"running","uptime_s":7141},{"commit":"a21d6984b525","cpu_pct":1.17,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":23239}],"cron":{"lab_ops":{"at":"2026-10-18T03:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T03:20:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-18T03:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T03:19:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T03:20:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
