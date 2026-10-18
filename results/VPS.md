# VPS · 2026-10-18 05:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 25m · restarts 1 · CPU 0.0% · mem 76 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 25m · restarts 1 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 8h 58m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (22%)
- **harvester** running · up 57m · restarts 7 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 4h 26m · restarts 1 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 26m · restarts 1 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 4h 24m · restarts 1 · CPU 8.4% · mem 596 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 8h 53m · restarts 0 · CPU 0.6% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ d25c4c8 (code 18b8892) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 05:45 UTC (0m ago) · HEAD last moved 10-18 05:30 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 18b8892 · dashboard 18b8892 · lab-api 18b8892 · lab-sync 18b8892 · research 18b8892 · trader a21d698 · main's code 18b8892

## Cron
- lab_ops: last 10-18 05:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 05:45 UTC (1m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-18 05:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 05:45 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 9e45b58fc829 · Lab 9e45b58fc829 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 05:46 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T05:46:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"18b8892","commit":"d25c4c8","head_moved":"2026-10-18T05:30:57+00:00","last_fetch":"2026-10-18T05:45:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"18b8892","dashboard":"18b8892","lab-api":"18b8892","lab-sync":"18b8892","research":"18b8892","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":75.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":15915},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":642492},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":1,"service":"dashboard","state":"running","uptime_s":15938},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.8,"restarts":0,"service":"db","state":"running","uptime_s":32286},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":7,"service":"harvester","state":"running","uptime_s":3467},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":15964},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.7,"restarts":1,"service":"lab-sync","state":"running","uptime_s":15981},{"commit":null,"cpu_pct":8.41,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":595.8,"restarts":1,"service":"research","state":"running","uptime_s":15899},{"commit":"a21d6984b525","cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":197.3,"restarts":0,"service":"trader","state":"running","uptime_s":31996}],"cron":{"lab_ops":{"at":"2026-10-18T05:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T05:45:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-18T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T05:46:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e45b58fc829","bundle_pending":null,"lab_bundle":"9e45b58fc829","last_ok":"2026-10-18T05:45:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
