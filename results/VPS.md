# VPS · 2026-10-20 18:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 43m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 42m · restarts 15 · CPU 0.2% · mem 110 MiB of 256 MiB (43%)
- **db** running (healthy) · up 2d 2h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 36m · restarts 1 · CPU 2.5% · mem 396 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 4h 43m · restarts 2 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 42m · restarts 3 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 4h 42m · restarts 3 · CPU 0.0% · mem 421 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 5h 8m · restarts 0 · CPU 0.3% · mem 190 MiB of 512 MiB (37%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 217cdc1 (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 18:53 UTC (0m ago) · HEAD last moved 10-20 18:39 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 18:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 18:50 UTC (3m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-20 18:07 UTC (46m ago), exit 0, 4.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 18:53 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 18:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T18:54:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"217cdc1","head_moved":"2026-10-20T18:39:18+00:00","last_fetch":"2026-10-20T18:53:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":16997},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":181719},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":109.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":16975},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":181719},{"commit":null,"cpu_pct":2.54,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":395.8,"restarts":1,"service":"harvester","state":"running","uptime_s":2208},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":16995},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":16976},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":421.0,"restarts":3,"service":"research","state":"running","uptime_s":16950},{"commit":"a21d6984b525","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":189.6,"restarts":0,"service":"trader","state":"running","uptime_s":18503}],"cron":{"lab_ops":{"at":"2026-10-20T18:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T18:50:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-20T18:07:05+00:00","exit":0,"seconds":4.1}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T18:53:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T18:53:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
