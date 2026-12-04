# VPS · 2026-12-04 23:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 0h · restarts 0 · CPU 0.0% · mem 270 MiB of 3072 MiB (9%)
- **autoheal** running (healthy) · up 47d 6h · restarts 0 · CPU 6.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 33d 6h · restarts 53 · CPU 0.2% · mem 16 MiB of 320 MiB (5%)
- **db** running (healthy) · up 47d 6h · restarts 0 · CPU 0.2% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 24d 4h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 5d 0h · restarts 0 · CPU 0.3% · mem 42 MiB of 192 MiB (22%)
- **lab-sync** running · up 5d 0h · restarts 0 · CPU 105.7% · mem 296 MiB of 576 MiB (51%)
- **research** running · up 5d 0h · restarts 0 · CPU 0.0% · mem 1039 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 0h · restarts 0 · CPU 1.7% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.6 of 95.8 GB used

## Checkout
- main @ e694693 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-04 23:12 UTC (0m ago) · HEAD last moved 12-04 22:59 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-04 23:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-04 23:10 UTC (3m ago), exit 0, 1.9 s
- trader_autodeploy: last 12-04 23:07 UTC (5m ago), exit 0, 7.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-04 23:13 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-04 23:13 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-04T23:13:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"e694693","head_moved":"2026-12-04T22:59:13+00:00","last_fetch":"2026-12-04T23:12:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":270.1,"restarts":0,"service":"analyzer","state":"running","uptime_s":435463},{"commit":null,"cpu_pct":6.6,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":4085262},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":2874737},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.2,"restarts":0,"service":"db","state":"running","uptime_s":4085262},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":2091321},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":42.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":435463},{"commit":null,"cpu_pct":105.66,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":295.7,"restarts":0,"service":"lab-sync","state":"running","uptime_s":435463},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1039.4,"restarts":0,"service":"research","state":"running","uptime_s":435463},{"commit":"efc9857b8379","cpu_pct":1.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.9,"restarts":0,"service":"trader","state":"running","uptime_s":435463}],"cron":{"lab_ops":{"at":"2026-12-04T23:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-04T23:10:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-12-04T23:07:08+00:00","exit":0,"seconds":7.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-04T23:13:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-04T23:13:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
