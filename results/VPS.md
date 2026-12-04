# VPS · 2026-12-04 22:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 0h · restarts 0 · CPU 103.0% · mem 471 MiB of 3072 MiB (15%)
- **autoheal** running (healthy) · up 47d 5h · restarts 0 · CPU 4.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 33d 5h · restarts 53 · CPU 0.3% · mem 16 MiB of 320 MiB (5%)
- **db** running (healthy) · up 47d 5h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 24d 4h · restarts 30 · CPU 1.3% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 5d 0h · restarts 0 · CPU 0.8% · mem 42 MiB of 192 MiB (22%)
- **lab-sync** running · up 5d 0h · restarts 0 · CPU 0.0% · mem 290 MiB of 576 MiB (50%)
- **research** running · up 5d 0h · restarts 0 · CPU 0.0% · mem 1042 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 0h · restarts 0 · CPU 0.9% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.6 of 95.8 GB used

## Checkout
- main @ a745184 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-04 22:17 UTC (0m ago) · HEAD last moved 12-04 22:11 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-04 22:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-04 22:15 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 12-04 22:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-04 22:17 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-04 22:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-04T22:18:07+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"a745184","head_moved":"2026-12-04T22:11:20+00:00","last_fetch":"2026-12-04T22:17:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":102.99,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":471.3,"restarts":0,"service":"analyzer","state":"running","uptime_s":432164},{"commit":null,"cpu_pct":4.88,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":4081964},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":2871439},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.9,"restarts":0,"service":"db","state":"running","uptime_s":4081964},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":2088023},{"commit":null,"cpu_pct":0.84,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":42.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":432164},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":290.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":432164},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1042.4,"restarts":0,"service":"research","state":"running","uptime_s":432164},{"commit":"efc9857b8379","cpu_pct":0.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.3,"restarts":0,"service":"trader","state":"running","uptime_s":432164}],"cron":{"lab_ops":{"at":"2026-12-04T22:17:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-04T22:15:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-12-04T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-04T22:17:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-04T22:17:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
