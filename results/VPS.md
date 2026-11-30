# VPS · 2026-11-30 01:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 46m · restarts 0 · CPU 0.0% · mem 198 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 42d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 28d 8h · restarts 53 · CPU 0.3% · mem 30 MiB of 320 MiB (9%)
- **db** running (healthy) · up 42d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 19d 6h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 2h 46m · restarts 0 · CPU 1.3% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 2h 46m · restarts 0 · CPU 0.0% · mem 134 MiB of 256 MiB (52%)
- **research** running · up 2h 46m · restarts 0 · CPU 0.0% · mem 590 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 2h 46m · restarts 0 · CPU 5.7% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 52.3 of 95.8 GB used

## Checkout
- main @ 7cc3d1d (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-30 01:01 UTC (0m ago) · HEAD last moved 11-30 00:53 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-30 01:01 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-30 01:00 UTC (1m ago), exit 0, 4.1 s
- trader_autodeploy: last 11-30 00:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-30 01:01 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-30 01:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-30T01:02:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"7cc3d1d","head_moved":"2026-11-30T00:53:53+00:00","last_fetch":"2026-11-30T01:01:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":197.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":10000},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3659799},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":2449275},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":3659799},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1665859},{"commit":null,"cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":10000},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":134.3,"restarts":0,"service":"lab-sync","state":"running","uptime_s":10000},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":589.5,"restarts":0,"service":"research","state":"running","uptime_s":10000},{"commit":"efc9857b8379","cpu_pct":5.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.3,"restarts":0,"service":"trader","state":"running","uptime_s":10000}],"cron":{"lab_ops":{"at":"2026-11-30T01:01:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-30T01:00:06+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-11-30T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":52.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-30T01:01:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-30T01:01:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
