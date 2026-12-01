# VPS · 2026-12-01 17:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 19h · restarts 0 · CPU 0.0% · mem 214 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 44d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 30d 1h · restarts 53 · CPU 1.0% · mem 17 MiB of 320 MiB (5%)
- **db** running (healthy) · up 44d 1h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 20d 23h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 1d 19h · restarts 0 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1d 19h · restarts 0 · CPU 0.0% · mem 183 MiB of 576 MiB (32%)
- **research** running · up 1d 19h · restarts 0 · CPU 102.8% · mem 1149 MiB of 4096 MiB (28%)
- **trader** running (healthy) · up 1d 19h · restarts 0 · CPU 19.7% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 54.4 of 95.8 GB used

## Checkout
- main @ 309d5af (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 12-01 17:53 UTC (0m ago) · HEAD last moved 12-01 17:42 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-01 17:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-01 17:50 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 12-01 17:07 UTC (46m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-01 17:53 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-01 17:53 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-12-01T17:54:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"309d5af","head_moved":"2026-12-01T17:42:53+00:00","last_fetch":"2026-12-01T17:53:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":213.5,"restarts":0,"service":"analyzer","state":"running","uptime_s":157120},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3806919},{"commit":null,"cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":2596395},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.6,"restarts":0,"service":"db","state":"running","uptime_s":3806919},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1812979},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":157120},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":183.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":157120},{"commit":null,"cpu_pct":102.77,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1148.9,"restarts":0,"service":"research","state":"running","uptime_s":157120},{"commit":"efc9857b8379","cpu_pct":19.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.9,"restarts":0,"service":"trader","state":"running","uptime_s":157120}],"cron":{"lab_ops":{"at":"2026-12-01T17:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-01T17:50:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-12-01T17:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":54.4},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-01T17:53:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-01T17:53:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
