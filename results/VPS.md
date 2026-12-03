# VPS · 2026-12-03 03:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 5h · restarts 0 · CPU 0.0% · mem 247 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 10h · restarts 0 · CPU 2.7% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 31d 10h · restarts 53 · CPU 0.2% · mem 26 MiB of 320 MiB (8%)
- **db** running (healthy) · up 45d 10h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 22d 9h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 5h · restarts 0 · CPU 5.7% · mem 47 MiB of 192 MiB (24%)
- **lab-sync** running · up 3d 5h · restarts 0 · CPU 1.0% · mem 226 MiB of 576 MiB (39%)
- **research** running · up 3d 5h · restarts 0 · CPU 0.0% · mem 1026 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 5h · restarts 0 · CPU 7.1% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.5 of 95.8 GB used

## Checkout
- main @ a2db9a4 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-03 03:25 UTC (-1m ago) · HEAD last moved 12-03 03:11 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 03:24 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 12-03 03:25 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 12-03 03:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 03:25 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 03:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T03:25:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"a2db9a4","head_moved":"2026-12-03T03:11:13+00:00","last_fetch":"2026-12-03T03:25:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":246.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":277783},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":3927582},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2717058},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":3927582},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1933642},{"commit":null,"cpu_pct":5.7,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":47.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":277783},{"commit":null,"cpu_pct":0.98,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":225.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":277783},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1026.0,"restarts":0,"service":"research","state":"running","uptime_s":277783},{"commit":"efc9857b8379","cpu_pct":7.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.6,"restarts":0,"service":"trader","state":"running","uptime_s":277783}],"cron":{"lab_ops":{"at":"2026-12-03T03:24:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-12-03T03:25:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-12-03T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T03:24:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T03:25:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
