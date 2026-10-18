# VPS · 2026-10-18 09:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 6m · restarts 2 · CPU 0.0% · mem 75 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3h 8m · restarts 2 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 12h 44m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 36m · restarts 11 · CPU 0.1% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 3h 8m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 8m · restarts 2 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 3h 8m · restarts 2 · CPU 116.4% · mem 1416 MiB of 4608 MiB (31%)
- **trader** running (healthy) · up 12h 39m · restarts 0 · CPU 1.5% · mem 192 MiB of 256 MiB (75%)

## Disk
- data/: 6.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ ae57db6 (code c46c321) · behind main 1 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-18 09:31 UTC (0m ago) · HEAD last moved 10-18 09:21 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 09:31 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 09:30 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-18 09:07 UTC (24m ago), exit 0, 4.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 09:31 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 10 task(s), about 0.0 h · status 10-18 09:32 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T09:32:03+00:00","checkout":{"behind":1,"branch":"main","changed":9,"code_commit":"c46c321","commit":"ae57db6","head_moved":"2026-10-18T09:21:53+00:00","last_fetch":"2026-10-18T09:31:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":74.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":11174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":656052},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":2,"service":"dashboard","state":"running","uptime_s":11306},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.6,"restarts":0,"service":"db","state":"running","uptime_s":45846},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":11,"service":"harvester","state":"running","uptime_s":2170},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":11326},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":11326},{"commit":null,"cpu_pct":116.36,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1416.2,"restarts":2,"service":"research","state":"running","uptime_s":11323},{"commit":"a21d6984b525","cpu_pct":1.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":192.4,"restarts":0,"service":"trader","state":"running","uptime_s":45557}],"cron":{"lab_ops":{"at":"2026-10-18T09:31:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T09:30:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-18T09:07:06+00:00","exit":0,"seconds":4.2}},"disk":{"data_gb":6.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":10,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T09:32:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T09:31:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
