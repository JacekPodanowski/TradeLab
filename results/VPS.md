# VPS · 2026-10-24 07:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 8 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20m · restarts 30 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 18m · restarts 38 · CPU 2.3% · mem 418 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 20m · restarts 8 · CPU 0.4% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 8 · CPU 0.0% · mem 106 MiB of 256 MiB (42%)
- **research** running · up 21m · restarts 8 · CPU 101.8% · mem 468 MiB of 6144 MiB (8%)
- **trader** running (healthy) · up 1d 21h · restarts 0 · CPU 2.3% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ e4403f3 (code 4e85b5a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 07:32 UTC (0m ago) · HEAD last moved 10-24 07:27 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 07:32 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 07:30 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-24 07:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 07:32 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 07:32 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T07:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4e85b5a","commit":"e4403f3","head_moved":"2026-10-24T07:27:31+00:00","last_fetch":"2026-10-24T07:32:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":8,"service":"analyzer","state":"running","uptime_s":1031},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":486459},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":30,"service":"dashboard","state":"running","uptime_s":1247},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.1,"restarts":0,"service":"db","state":"running","uptime_s":486459},{"commit":null,"cpu_pct":2.32,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":417.6,"restarts":38,"service":"harvester","state":"running","uptime_s":1106},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":8,"service":"lab-api","state":"running","uptime_s":1242},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.3,"restarts":8,"service":"lab-sync","state":"running","uptime_s":1292},{"commit":null,"cpu_pct":101.85,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":468.3,"restarts":8,"service":"research","state":"running","uptime_s":1286},{"commit":"efc9857b8379","cpu_pct":2.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.9,"restarts":0,"service":"trader","state":"running","uptime_s":162675}],"cron":{"lab_ops":{"at":"2026-10-24T07:32:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T07:30:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-24T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T07:32:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T07:32:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
