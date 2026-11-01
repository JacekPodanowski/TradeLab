# VPS · 2026-11-01 06:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 30m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 31m · restarts 51 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 14h · restarts 0 · CPU 0.6% · mem 33 MiB of 128 MiB (25%)
- **harvester** running · up 16m · restarts 12 · CPU 26.1% · mem 397 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 8h 32m · restarts 16 · CPU 0.6% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 32m · restarts 16 · CPU 0.0% · mem 148 MiB of 512 MiB (29%)
- **research** running · up 8h 31m · restarts 16 · CPU 0.0% · mem 742 MiB of 4096 MiB (18%)
- **trader** running (healthy) · up 5d 17h · restarts 0 · CPU 0.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ 3faf9c8 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 06:36 UTC (0m ago) · HEAD last moved 11-01 06:31 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 06:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 06:35 UTC (1m ago), exit 0, 3.8 s
- trader_autodeploy: last 11-01 06:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 06:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 8f85b031c125 · Lab 8f85b031c125 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 06:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T06:37:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"3faf9c8","head_moved":"2026-11-01T06:31:11+00:00","last_fetch":"2026-11-01T06:36:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":30650},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1174301},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":30694},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":32.6,"restarts":0,"service":"db","state":"running","uptime_s":1174301},{"commit":null,"cpu_pct":26.07,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":397.0,"restarts":12,"service":"harvester","state":"running","uptime_s":971},{"commit":null,"cpu_pct":0.62,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":30734},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":148.3,"restarts":16,"service":"lab-sync","state":"running","uptime_s":30746},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":742.0,"restarts":16,"service":"research","state":"running","uptime_s":30716},{"commit":"efc9857b8379","cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":493767}],"cron":{"lab_ops":{"at":"2026-11-01T06:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T06:35:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-11-01T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T06:36:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8f85b031c125","bundle_pending":null,"lab_bundle":"8f85b031c125","last_ok":"2026-11-01T06:36:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
