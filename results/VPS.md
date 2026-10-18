# VPS · 2026-10-18 08:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 30m · restarts 2 · CPU 0.0% · mem 75 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 13h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 2h 32m · restarts 2 · CPU 0.6% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 12h 8m · restarts 0 · CPU 1.4% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 0m · restarts 11 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 32m · restarts 2 · CPU 1.9% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 32m · restarts 2 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 2h 32m · restarts 2 · CPU 105.8% · mem 3020 MiB of 4608 MiB (66%)
- **trader** running (healthy) · up 12h 3m · restarts 0 · CPU 0.3% · mem 181 MiB of 256 MiB (71%)

## Disk
- data/: 6.09 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ f5baec9 (code c46c321) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 08:55 UTC (0m ago) · HEAD last moved 10-18 08:45 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 08:55 UTC (0m ago), exit 0, 2.6 s
- lab_watchdog: last 10-18 08:55 UTC (0m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-18 08:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 08:55 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 115 task(s), about 0.1 h · status 10-18 08:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T08:56:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"c46c321","commit":"f5baec9","head_moved":"2026-10-18T08:45:11+00:00","last_fetch":"2026-10-18T08:55:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":74.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":9013},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":653891},{"commit":null,"cpu_pct":0.64,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.4,"restarts":2,"service":"dashboard","state":"running","uptime_s":9145},{"commit":null,"cpu_pct":1.43,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.9,"restarts":0,"service":"db","state":"running","uptime_s":43685},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.0,"restarts":11,"service":"harvester","state":"running","uptime_s":9},{"commit":null,"cpu_pct":1.95,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":9165},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":9165},{"commit":null,"cpu_pct":105.83,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3019.8,"restarts":2,"service":"research","state":"running","uptime_s":9161},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":181.0,"restarts":0,"service":"trader","state":"running","uptime_s":43395}],"cron":{"lab_ops":{"at":"2026-10-18T08:55:04+00:00","exit":0,"seconds":2.6},"lab_watchdog":{"at":"2026-10-18T08:55:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-18T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.09,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":115,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T08:55:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T08:55:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
