# VPS · 2026-12-01 22:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 0h · restarts 0 · CPU 102.0% · mem 388 MiB of 3072 MiB (13%)
- **autoheal** running (healthy) · up 44d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 30d 5h · restarts 53 · CPU 6.5% · mem 19 MiB of 320 MiB (6%)
- **db** running (healthy) · up 44d 5h · restarts 0 · CPU 7.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 21d 4h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 0h · restarts 0 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2d 0h · restarts 0 · CPU 82.9% · mem 170 MiB of 576 MiB (30%)
- **research** running · up 2d 0h · restarts 0 · CPU 100.4% · mem 1082 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 0h · restarts 0 · CPU 1.5% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 54.4 of 95.8 GB used

## Checkout
- main @ 1583438 (code 5dc714a) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 12-01 22:17 UTC (1m ago) · HEAD last moved 12-01 22:11 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-01 22:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-01 22:15 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 12-01 22:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-01 22:18 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-01 22:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-12-01T22:18:06+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"5dc714a","commit":"1583438","head_moved":"2026-12-01T22:11:41+00:00","last_fetch":"2026-12-01T22:17:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":102.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":387.5,"restarts":0,"service":"analyzer","state":"running","uptime_s":172964},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3822763},{"commit":null,"cpu_pct":6.46,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":19.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2612238},{"commit":null,"cpu_pct":6.96,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.7,"restarts":0,"service":"db","state":"running","uptime_s":3822763},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1828822},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":172964},{"commit":null,"cpu_pct":82.88,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":170.5,"restarts":0,"service":"lab-sync","state":"running","uptime_s":172964},{"commit":null,"cpu_pct":100.41,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1082.4,"restarts":0,"service":"research","state":"running","uptime_s":172964},{"commit":"efc9857b8379","cpu_pct":1.53,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":203.6,"restarts":0,"service":"trader","state":"running","uptime_s":172964}],"cron":{"lab_ops":{"at":"2026-12-01T22:17:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-01T22:15:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-12-01T22:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":54.4},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-01T22:17:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-01T22:18:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
