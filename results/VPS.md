# VPS · 2026-11-01 03:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 29m · restarts 16 · CPU 0.0% · mem 183 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 30m · restarts 51 · CPU 67.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 4h 38m · restarts 11 · CPU 10.4% · mem 434 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 5h 31m · restarts 16 · CPU 0.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 5h 31m · restarts 16 · CPU 0.0% · mem 158 MiB of 512 MiB (31%)
- **research** running · up 5h 30m · restarts 16 · CPU 0.0% · mem 689 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 5d 14h · restarts 0 · CPU 0.7% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.1 of 95.8 GB used

## Checkout
- main @ 025ddb1 (code 00e5eba) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 11-01 03:35 UTC (0m ago) · HEAD last moved 11-01 03:20 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 03:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 03:35 UTC (1m ago), exit 0, 2.5 s
- trader_autodeploy: last 11-01 03:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 03:35 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader eff4916e2c06 · Lab eff4916e2c06 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 03:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T03:36:05+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"00e5eba","commit":"025ddb1","head_moved":"2026-11-01T03:20:44+00:00","last_fetch":"2026-11-01T03:35:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":182.9,"restarts":16,"service":"analyzer","state":"running","uptime_s":19791},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1163442},{"commit":null,"cpu_pct":67.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.7,"restarts":51,"service":"dashboard","state":"running","uptime_s":19835},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.6,"restarts":0,"service":"db","state":"running","uptime_s":1163442},{"commit":null,"cpu_pct":10.37,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":433.9,"restarts":11,"service":"harvester","state":"running","uptime_s":16729},{"commit":null,"cpu_pct":0.62,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":16,"service":"lab-api","state":"running","uptime_s":19875},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":157.7,"restarts":16,"service":"lab-sync","state":"running","uptime_s":19887},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":689.0,"restarts":16,"service":"research","state":"running","uptime_s":19857},{"commit":"efc9857b8379","cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.6,"restarts":0,"service":"trader","state":"running","uptime_s":482908}],"cron":{"lab_ops":{"at":"2026-11-01T03:35:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T03:35:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-11-01T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T03:35:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"eff4916e2c06","bundle_pending":null,"lab_bundle":"eff4916e2c06","last_ok":"2026-11-01T03:35:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
