# VPS · 2026-11-01 09:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 26m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 11h 27m · restarts 51 · CPU 0.3% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 17h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 56m · restarts 14 · CPU 6.7% · mem 414 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 11h 28m · restarts 16 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 11h 28m · restarts 16 · CPU 0.1% · mem 149 MiB of 512 MiB (29%)
- **research** running · up 11h 27m · restarts 16 · CPU 0.0% · mem 906 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 5d 20h · restarts 0 · CPU 0.5% · mem 216 MiB of 512 MiB (42%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ b30e14d (code 00e5eba) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 09:32 UTC (0m ago) · HEAD last moved 11-01 09:25 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 09:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 09:30 UTC (2m ago), exit 0, 3.2 s
- trader_autodeploy: last 11-01 09:07 UTC (25m ago), exit 0, 4.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 09:32 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62feeeb368d · Lab b62feeeb368d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 09:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T09:33:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"00e5eba","commit":"b30e14d","head_moved":"2026-11-01T09:25:04+00:00","last_fetch":"2026-11-01T09:32:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":41209},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1184860},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.1,"restarts":51,"service":"dashboard","state":"running","uptime_s":41253},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1184860},{"commit":null,"cpu_pct":6.68,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":414.1,"restarts":14,"service":"harvester","state":"running","uptime_s":3401},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":41293},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":148.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":41305},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":905.7,"restarts":16,"service":"research","state":"running","uptime_s":41276},{"commit":"efc9857b8379","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":216.3,"restarts":0,"service":"trader","state":"running","uptime_s":504326}],"cron":{"lab_ops":{"at":"2026-11-01T09:32:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T09:30:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-11-01T09:07:06+00:00","exit":0,"seconds":4.8}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T09:32:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62feeeb368d","bundle_pending":null,"lab_bundle":"b62feeeb368d","last_ok":"2026-11-01T09:32:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
