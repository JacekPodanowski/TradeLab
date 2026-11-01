# VPS · 2026-11-01 01:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 7m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 8m · restarts 51 · CPU 1.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 8h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 2h 16m · restarts 11 · CPU 5.0% · mem 513 MiB of 1152 MiB (45%)
- **lab-api** running (healthy) · up 3h 9m · restarts 16 · CPU 1.9% · mem 68 MiB of 192 MiB (35%)
- **lab-sync** running · up 3h 9m · restarts 16 · CPU 0.1% · mem 142 MiB of 384 MiB (37%)
- **research** running · up 3h 8m · restarts 16 · CPU 0.0% · mem 486 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 5d 11h · restarts 0 · CPU 0.6% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 778ba5e (code 00e5eba) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-01 01:14 UTC (0m ago) · HEAD last moved 11-01 00:59 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 01:13 UTC (0m ago), exit 0, 2.1 s
- lab_watchdog: last 11-01 01:10 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 11-01 01:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 01:13 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 63b3d8d10f2a · Lab 63b3d8d10f2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 01:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T01:14:01+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"00e5eba","commit":"778ba5e","head_moved":"2026-11-01T00:59:13+00:00","last_fetch":"2026-11-01T01:14:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":11267},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1154918},{"commit":null,"cpu_pct":1.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":11311},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":1154918},{"commit":null,"cpu_pct":5.01,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":512.7,"restarts":11,"service":"harvester","state":"running","uptime_s":8205},{"commit":null,"cpu_pct":1.86,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.8,"restarts":16,"service":"lab-api","state":"running","uptime_s":11351},{"commit":null,"cpu_pct":0.1,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":141.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":11363},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":486.1,"restarts":16,"service":"research","state":"running","uptime_s":11334},{"commit":"efc9857b8379","cpu_pct":0.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.3,"restarts":0,"service":"trader","state":"running","uptime_s":474384}],"cron":{"lab_ops":{"at":"2026-11-01T01:13:04+00:00","exit":0,"seconds":2.1},"lab_watchdog":{"at":"2026-11-01T01:10:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-11-01T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T01:13:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"63b3d8d10f2a","bundle_pending":null,"lab_bundle":"63b3d8d10f2a","last_ok":"2026-11-01T01:13:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
