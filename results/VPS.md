# VPS · 2026-11-01 05:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 19m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 20m · restarts 51 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 13h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 6h 28m · restarts 11 · CPU 2.7% · mem 450 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 7h 21m · restarts 16 · CPU 0.7% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 7h 21m · restarts 16 · CPU 0.0% · mem 132 MiB of 512 MiB (26%)
- **research** running · up 7h 20m · restarts 16 · CPU 104.9% · mem 1666 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 5d 15h · restarts 0 · CPU 0.8% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.2 of 95.8 GB used

## Checkout
- main @ 0f73825 (code 00e5eba) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 11-01 05:25 UTC (0m ago) · HEAD last moved 11-01 05:11 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 05:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 05:25 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-01 05:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 05:25 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 04b2d2e9f85d · Lab 04b2d2e9f85d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 05:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T05:26:04+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"00e5eba","commit":"0f73825","head_moved":"2026-11-01T05:11:42+00:00","last_fetch":"2026-11-01T05:25:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":26391},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1170041},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":26435},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1170041},{"commit":null,"cpu_pct":2.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":450.3,"restarts":11,"service":"harvester","state":"running","uptime_s":23328},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":26475},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":132.2,"restarts":16,"service":"lab-sync","state":"running","uptime_s":26486},{"commit":null,"cpu_pct":104.91,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1666.0,"restarts":16,"service":"research","state":"running","uptime_s":26457},{"commit":"efc9857b8379","cpu_pct":0.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":489507}],"cron":{"lab_ops":{"at":"2026-11-01T05:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T05:25:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-01T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T05:25:13+00:00"},"trader":{"broker_connected":true,"bundle_applied":"04b2d2e9f85d","bundle_pending":null,"lab_bundle":"04b2d2e9f85d","last_ok":"2026-11-01T05:25:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
