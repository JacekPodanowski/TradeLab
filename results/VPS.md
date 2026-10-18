# VPS · 2026-10-18 09:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 41m · restarts 2 · CPU 0.0% · mem 75 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 13h · restarts 0 · CPU 8.3% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 2h 43m · restarts 2 · CPU 0.2% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 12h 19m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 11m · restarts 11 · CPU 0.1% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 43m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 43m · restarts 2 · CPU 86.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 2h 43m · restarts 2 · CPU 213.6% · mem 2441 MiB of 4608 MiB (53%)
- **trader** running (healthy) · up 12h 14m · restarts 0 · CPU 3.4% · mem 197 MiB of 256 MiB (77%)

## Disk
- data/: 6.09 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ c93fe7e (code c46c321) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 09:07 UTC (-1m ago) · HEAD last moved 10-18 09:00 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 09:06 UTC (0m ago), exit 0, 1.5 s
- lab_watchdog: last 10-18 09:05 UTC (1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-18 08:07 UTC (1h 0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 09:06 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 49 task(s), about 0.0 h · status 10-18 09:07 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T09:07:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"c46c321","commit":"c93fe7e","head_moved":"2026-10-18T09:00:55+00:00","last_fetch":"2026-10-18T09:07:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":74.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":9672},{"commit":null,"cpu_pct":8.34,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":654551},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.4,"restarts":2,"service":"dashboard","state":"running","uptime_s":9805},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.9,"restarts":0,"service":"db","state":"running","uptime_s":44344},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.0,"restarts":11,"service":"harvester","state":"running","uptime_s":668},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":9825},{"commit":null,"cpu_pct":86.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":9825},{"commit":null,"cpu_pct":213.57,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2441.2,"restarts":2,"service":"research","state":"running","uptime_s":9821},{"commit":"a21d6984b525","cpu_pct":3.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":196.8,"restarts":0,"service":"trader","state":"running","uptime_s":44055}],"cron":{"lab_ops":{"at":"2026-10-18T09:06:03+00:00","exit":0,"seconds":1.5},"lab_watchdog":{"at":"2026-10-18T09:05:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-18T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.09,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":49,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T09:07:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T09:06:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
