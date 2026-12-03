# VPS · 2026-12-03 17:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 19h · restarts 0 · CPU 0.0% · mem 248 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 46d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 32d 1h · restarts 53 · CPU 0.2% · mem 18 MiB of 320 MiB (6%)
- **db** running (healthy) · up 46d 1h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 22d 23h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 19h · restarts 0 · CPU 1.1% · mem 50 MiB of 192 MiB (26%)
- **lab-sync** running · up 3d 19h · restarts 0 · CPU 0.0% · mem 252 MiB of 576 MiB (44%)
- **research** running · up 3d 19h · restarts 0 · CPU 0.0% · mem 1016 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 19h · restarts 0 · CPU 3.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 7ccc91c (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-03 17:53 UTC (0m ago) · HEAD last moved 12-03 17:42 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 17:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 17:50 UTC (4m ago), exit 0, 1.3 s
- trader_autodeploy: last 12-03 17:07 UTC (46m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 17:53 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 17:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T17:54:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"7ccc91c","head_moved":"2026-12-03T17:42:49+00:00","last_fetch":"2026-12-03T17:53:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":247.7,"restarts":0,"service":"analyzer","state":"running","uptime_s":329921},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3979720},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":18.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2769195},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.8,"restarts":0,"service":"db","state":"running","uptime_s":3979720},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1985779},{"commit":null,"cpu_pct":1.14,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":50.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":329921},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":252.5,"restarts":0,"service":"lab-sync","state":"running","uptime_s":329921},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1016.0,"restarts":0,"service":"research","state":"running","uptime_s":329921},{"commit":"efc9857b8379","cpu_pct":3.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.0,"restarts":0,"service":"trader","state":"running","uptime_s":329921}],"cron":{"lab_ops":{"at":"2026-12-03T17:53:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T17:50:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-12-03T17:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T17:53:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T17:53:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
