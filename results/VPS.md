# VPS · 2026-12-03 16:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 17h · restarts 0 · CPU 0.0% · mem 248 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 23h · restarts 0 · CPU 0.9% · mem 9 MiB of 64 MiB (14%)
- **dashboard** running (healthy) · up 31d 23h · restarts 53 · CPU 0.2% · mem 18 MiB of 320 MiB (6%)
- **db** running (healthy) · up 45d 23h · restarts 0 · CPU 4.4% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 22d 21h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 17h · restarts 0 · CPU 0.2% · mem 51 MiB of 192 MiB (27%)
- **lab-sync** running · up 3d 17h · restarts 0 · CPU 0.0% · mem 247 MiB of 576 MiB (43%)
- **research** running · up 3d 17h · restarts 0 · CPU 103.1% · mem 1017 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 17h · restarts 0 · CPU 12.8% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 991a22d (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 12-03 16:03 UTC (0m ago) · HEAD last moved 12-03 15:51 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 16:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 16:00 UTC (3m ago), exit 0, 3.6 s
- trader_autodeploy: last 12-03 15:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 16:03 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 16:02 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T16:04:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"991a22d","head_moved":"2026-12-03T15:51:42+00:00","last_fetch":"2026-12-03T16:03:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":248.0,"restarts":0,"service":"analyzer","state":"running","uptime_s":323320},{"commit":null,"cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":3973119},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":2762595},{"commit":null,"cpu_pct":4.4,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.8,"restarts":0,"service":"db","state":"running","uptime_s":3973119},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1979179},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":51.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":323320},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":246.6,"restarts":0,"service":"lab-sync","state":"running","uptime_s":323320},{"commit":null,"cpu_pct":103.12,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1017.0,"restarts":0,"service":"research","state":"running","uptime_s":323320},{"commit":"efc9857b8379","cpu_pct":12.79,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.3,"restarts":0,"service":"trader","state":"running","uptime_s":323320}],"cron":{"lab_ops":{"at":"2026-12-03T16:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T16:00:04+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-12-03T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T16:02:20+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T16:03:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
