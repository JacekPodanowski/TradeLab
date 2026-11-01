# VPS · 2026-11-01 07:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 3m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 4m · restarts 51 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 14h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 49m · restarts 12 · CPU 3.2% · mem 424 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 9h 5m · restarts 16 · CPU 0.3% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 9h 5m · restarts 16 · CPU 107.2% · mem 150 MiB of 512 MiB (29%)
- **research** running · up 9h 4m · restarts 16 · CPU 106.1% · mem 968 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 17h · restarts 0 · CPU 133.2% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.3 of 95.8 GB used

## Checkout
- main @ 4858aa6 (code 00e5eba) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-01 07:09 UTC (0m ago) · HEAD last moved 11-01 07:02 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 07:09 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-01 07:10 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 11-01 07:07 UTC (2m ago), exit 0, 5.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 07:10 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 8f85b031c125 · Lab 8f85b031c125 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 07:08 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T07:10:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"00e5eba","commit":"4858aa6","head_moved":"2026-11-01T07:02:43+00:00","last_fetch":"2026-11-01T07:09:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":32631},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1176282},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":32675},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1176282},{"commit":null,"cpu_pct":3.24,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":423.6,"restarts":12,"service":"harvester","state":"running","uptime_s":2952},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":32716},{"commit":null,"cpu_pct":107.22,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":149.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":32727},{"commit":null,"cpu_pct":106.1,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":967.9,"restarts":16,"service":"research","state":"running","uptime_s":32698},{"commit":"efc9857b8379","cpu_pct":133.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":495748}],"cron":{"lab_ops":{"at":"2026-11-01T07:09:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-01T07:10:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-11-01T07:07:06+00:00","exit":0,"seconds":5.3}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T07:08:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8f85b031c125","bundle_pending":null,"lab_bundle":"8f85b031c125","last_ok":"2026-11-01T07:10:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
