# VPS · 2026-10-31 23:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 17m · restarts 16 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 6h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 18m · restarts 51 · CPU 0.3% · mem 70 MiB of 256 MiB (28%)
- **db** running (healthy) · up 13d 6h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 26m · restarts 11 · CPU 5.8% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 19m · restarts 16 · CPU 0.4% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1h 19m · restarts 16 · CPU 0.0% · mem 123 MiB of 384 MiB (32%)
- **research** running · up 1h 18m · restarts 16 · CPU 0.0% · mem 409 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 5d 9h · restarts 0 · CPU 0.9% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ bd8907f (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 23:23 UTC (0m ago) · HEAD last moved 10-31 23:08 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 10-31 23:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 23:20 UTC (3m ago), exit 0, 4.7 s
- trader_autodeploy: last 10-31 23:07 UTC (16m ago), exit 0, 9.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 23:23 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f25eb650a783 · Lab f25eb650a783 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 23:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T23:24:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"bd8907f","head_moved":"2026-10-31T23:08:35+00:00","last_fetch":"2026-10-31T23:23:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":176.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":4669},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1148319},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.4,"restarts":51,"service":"dashboard","state":"running","uptime_s":4713},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.4,"restarts":0,"service":"db","state":"running","uptime_s":1148319},{"commit":null,"cpu_pct":5.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":378.2,"restarts":11,"service":"harvester","state":"running","uptime_s":1606},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":4753},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":123.3,"restarts":16,"service":"lab-sync","state":"running","uptime_s":4764},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":408.8,"restarts":16,"service":"research","state":"running","uptime_s":4735},{"commit":"efc9857b8379","cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.2,"restarts":0,"service":"trader","state":"running","uptime_s":467785}],"cron":{"lab_ops":{"at":"2026-10-31T23:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T23:20:07+00:00","exit":0,"seconds":4.7},"trader_autodeploy":{"at":"2026-10-31T23:07:11+00:00","exit":0,"seconds":9.1}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T23:23:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f25eb650a783","bundle_pending":null,"lab_bundle":"f25eb650a783","last_ok":"2026-10-31T23:23:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
