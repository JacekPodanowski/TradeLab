# VPS · 2026-10-18 07:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 2 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 53m · restarts 2 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10h 29m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 26m · restarts 9 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 53m · restarts 2 · CPU 1.0% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 53m · restarts 2 · CPU 0.0% · mem 87 MiB of 256 MiB (34%)
- **research** running · up 53m · restarts 2 · CPU 243.5% · mem 1740 MiB of 4608 MiB (38%)
- **trader** running (healthy) · up 10h 24m · restarts 0 · CPU 0.4% · mem 191 MiB of 256 MiB (75%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 1b343fe (code c46c321) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-18 07:16 UTC (0m ago) · HEAD last moved 10-18 07:10 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer c46c321 · dashboard c46c321 · lab-api c46c321 · lab-sync c46c321 · research c46c321 · trader a21d698 · main's code c46c321

## Cron
- lab_ops: last 10-18 07:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 07:15 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-18 07:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 07:16 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 685bc0bc2b87 · Lab 685bc0bc2b87 · the same

## Research
- ON (default: default on) · queue 514 task(s), about 0.1 h · status 10-18 07:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T07:17:11+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"c46c321","commit":"1b343fe","head_moved":"2026-10-18T07:10:40+00:00","last_fetch":"2026-10-18T07:16:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c46c321","dashboard":"c46c321","lab-api":"c46c321","lab-sync":"c46c321","research":"c46c321","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":3082},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":647960},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":2,"service":"dashboard","state":"running","uptime_s":3214},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":37754},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":9,"service":"harvester","state":"running","uptime_s":1578},{"commit":null,"cpu_pct":1.0,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":3234},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":3234},{"commit":null,"cpu_pct":243.46,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1739.8,"restarts":2,"service":"research","state":"running","uptime_s":3230},{"commit":"a21d6984b525","cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":190.8,"restarts":0,"service":"trader","state":"running","uptime_s":37464}],"cron":{"lab_ops":{"at":"2026-10-18T07:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T07:15:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-18T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":514,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T07:17:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"685bc0bc2b87","bundle_pending":null,"lab_bundle":"685bc0bc2b87","last_ok":"2026-10-18T07:16:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
