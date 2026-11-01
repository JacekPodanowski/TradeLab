# VPS · 2026-11-01 04:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 13m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 14m · restarts 51 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 11h · restarts 0 · CPU 7.7% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 5h 22m · restarts 11 · CPU 87.9% · mem 493 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 6h 15m · restarts 16 · CPU 0.8% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 6h 15m · restarts 16 · CPU 0.0% · mem 128 MiB of 512 MiB (25%)
- **research** running · up 6h 14m · restarts 16 · CPU 0.1% · mem 706 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 5d 14h · restarts 0 · CPU 5.5% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.2 of 95.8 GB used

## Checkout
- main @ fa598c3 (code 00e5eba) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 11-01 04:20 UTC (0m ago) · HEAD last moved 11-01 04:08 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 04:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 04:20 UTC (0m ago), exit 0, 5.0 s
- trader_autodeploy: last 11-01 04:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 04:19 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader a74aa8bdc08c · Lab a74aa8bdc08c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 04:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T04:20:07+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"00e5eba","commit":"fa598c3","head_moved":"2026-11-01T04:08:23+00:00","last_fetch":"2026-11-01T04:20:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":22433},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1166083},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":22477},{"commit":null,"cpu_pct":7.67,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1166083},{"commit":null,"cpu_pct":87.89,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":493.3,"restarts":11,"service":"harvester","state":"running","uptime_s":19370},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":22517},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":128.0,"restarts":16,"service":"lab-sync","state":"running","uptime_s":22528},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":705.8,"restarts":16,"service":"research","state":"running","uptime_s":22499},{"commit":"efc9857b8379","cpu_pct":5.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":485549}],"cron":{"lab_ops":{"at":"2026-11-01T04:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T04:20:06+00:00","exit":0,"seconds":5.0},"trader_autodeploy":{"at":"2026-11-01T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T04:19:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a74aa8bdc08c","bundle_pending":null,"lab_bundle":"a74aa8bdc08c","last_ok":"2026-11-01T04:19:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
