# VPS · 2026-12-04 23:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 1h · restarts 0 · CPU 0.0% · mem 264 MiB of 3072 MiB (9%)
- **autoheal** running (healthy) · up 47d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 33d 6h · restarts 53 · CPU 0.3% · mem 19 MiB of 320 MiB (6%)
- **db** running (healthy) · up 47d 7h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 24d 5h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 5d 1h · restarts 0 · CPU 0.2% · mem 46 MiB of 192 MiB (24%)
- **lab-sync** running · up 5d 1h · restarts 0 · CPU 0.0% · mem 287 MiB of 576 MiB (50%)
- **research** running · up 5d 1h · restarts 0 · CPU 102.2% · mem 1264 MiB of 4096 MiB (31%)
- **trader** running (healthy) · up 5d 1h · restarts 0 · CPU 7.7% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.6 of 95.8 GB used

## Checkout
- main @ bf46694 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 12-04 23:34 UTC (0m ago) · HEAD last moved 12-04 23:29 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-04 23:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-04 23:35 UTC (0m ago), exit 0, 3.5 s
- trader_autodeploy: last 12-04 23:07 UTC (27m ago), exit 0, 7.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-04 23:34 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-04 23:33 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-04T23:35:07+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"bf46694","head_moved":"2026-12-04T23:29:22+00:00","last_fetch":"2026-12-04T23:34:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":263.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":436784},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":4086583},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":18.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":2876059},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.3,"restarts":0,"service":"db","state":"running","uptime_s":4086583},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":2092643},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":45.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":436784},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":287.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":436784},{"commit":null,"cpu_pct":102.24,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1263.6,"restarts":0,"service":"research","state":"running","uptime_s":436784},{"commit":"efc9857b8379","cpu_pct":7.69,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.1,"restarts":0,"service":"trader","state":"running","uptime_s":436784}],"cron":{"lab_ops":{"at":"2026-12-04T23:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-04T23:35:06+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-12-04T23:07:08+00:00","exit":0,"seconds":7.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-04T23:33:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-04T23:34:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
