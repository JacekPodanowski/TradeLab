# VPS · 2026-12-04 04:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 5h · restarts 0 · CPU 0.0% · mem 260 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 46d 11h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 32d 11h · restarts 53 · CPU 0.2% · mem 21 MiB of 320 MiB (7%)
- **db** running (healthy) · up 46d 11h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 23d 9h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 4d 5h · restarts 0 · CPU 0.5% · mem 42 MiB of 192 MiB (22%)
- **lab-sync** running · up 4d 5h · restarts 0 · CPU 98.8% · mem 289 MiB of 576 MiB (50%)
- **research** running · up 4d 5h · restarts 0 · CPU 0.0% · mem 1011 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 4d 5h · restarts 0 · CPU 55.6% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.5 of 95.8 GB used

## Checkout
- main @ 127b954 (code 5dc714a) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 12-04 04:08 UTC (1m ago) · HEAD last moved 12-04 03:59 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-04 04:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-04 04:10 UTC (0m ago), exit 0, 1.1 s
- trader_autodeploy: last 12-04 04:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-04 04:09 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-04 04:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-04T04:10:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"5dc714a","commit":"127b954","head_moved":"2026-12-04T03:59:18+00:00","last_fetch":"2026-12-04T04:08:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":260.0,"restarts":0,"service":"analyzer","state":"running","uptime_s":366880},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":4016679},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":21.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2806155},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":4016679},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":2022739},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":42.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":366880},{"commit":null,"cpu_pct":98.81,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":289.0,"restarts":0,"service":"lab-sync","state":"running","uptime_s":366880},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1011.0,"restarts":0,"service":"research","state":"running","uptime_s":366880},{"commit":"efc9857b8379","cpu_pct":55.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.2,"restarts":0,"service":"trader","state":"running","uptime_s":366880}],"cron":{"lab_ops":{"at":"2026-12-04T04:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-04T04:10:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-12-04T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-04T04:09:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-04T04:09:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
