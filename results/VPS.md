# VPS · 2026-10-24 07:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 39m · restarts 8 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 42m · restarts 30 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 10m · restarts 39 · CPU 12.5% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 42m · restarts 8 · CPU 0.8% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 43m · restarts 8 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 43m · restarts 8 · CPU 113.1% · mem 244 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 21h · restarts 0 · CPU 81.9% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ ae2fab6 (code 4e85b5a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-24 07:54 UTC (0m ago) · HEAD last moved 10-24 07:43 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 07:54 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 07:55 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-24 07:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 07:54 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 07:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T07:55:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"4e85b5a","commit":"ae2fab6","head_moved":"2026-10-24T07:43:17+00:00","last_fetch":"2026-10-24T07:54:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":2352},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":487780},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":30,"service":"dashboard","state":"running","uptime_s":2568},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.7,"restarts":0,"service":"db","state":"running","uptime_s":487780},{"commit":null,"cpu_pct":12.47,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":377.6,"restarts":39,"service":"harvester","state":"running","uptime_s":624},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":8,"service":"lab-api","state":"running","uptime_s":2562},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.3,"restarts":8,"service":"lab-sync","state":"running","uptime_s":2613},{"commit":null,"cpu_pct":113.09,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":243.5,"restarts":8,"service":"research","state":"running","uptime_s":2607},{"commit":"efc9857b8379","cpu_pct":81.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.0,"restarts":0,"service":"trader","state":"running","uptime_s":163995}],"cron":{"lab_ops":{"at":"2026-10-24T07:54:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T07:55:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-24T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T07:54:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T07:54:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
