# VPS · 2026-10-18 06:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 2 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 11h · restarts 0 · CPU 4.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 21m · restarts 2 · CPU 53.9% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 9h 57m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 55m · restarts 8 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 21m · restarts 2 · CPU 1.4% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 2 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 21m · restarts 2 · CPU 116.7% · mem 2696 MiB of 4608 MiB (59%)
- **trader** running (healthy) · up 9h 52m · restarts 0 · CPU 19.9% · mem 192 MiB of 256 MiB (75%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ fbeb716 (code c46c321) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-18 06:44 UTC (0m ago) · HEAD last moved 10-18 06:39 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 06:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 06:45 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-18 06:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 06:44 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 615 task(s), about 0.2 h · status 10-18 06:44 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T06:45:03+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"c46c321","commit":"fbeb716","head_moved":"2026-10-18T06:39:09+00:00","last_fetch":"2026-10-18T06:44:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":1154},{"commit":null,"cpu_pct":4.03,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":646033},{"commit":null,"cpu_pct":53.88,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":2,"service":"dashboard","state":"running","uptime_s":1287},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":35826},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":8,"service":"harvester","state":"running","uptime_s":3329},{"commit":null,"cpu_pct":1.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":1307},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":1307},{"commit":null,"cpu_pct":116.68,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2696.2,"restarts":2,"service":"research","state":"running","uptime_s":1303},{"commit":"a21d6984b525","cpu_pct":19.95,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":192.5,"restarts":0,"service":"trader","state":"running","uptime_s":35537}],"cron":{"lab_ops":{"at":"2026-10-18T06:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T06:45:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-18T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":615,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T06:44:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T06:44:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
