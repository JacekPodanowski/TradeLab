# VPS · 2026-11-01 00:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 1m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 2m · restarts 51 · CPU 0.3% · mem 70 MiB of 256 MiB (28%)
- **db** running (healthy) · up 13d 7h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 1h 10m · restarts 11 · CPU 48.8% · mem 462 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 2h 3m · restarts 16 · CPU 1.1% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 2h 3m · restarts 16 · CPU 0.0% · mem 125 MiB of 384 MiB (32%)
- **research** running · up 2h 2m · restarts 16 · CPU 138.1% · mem 1000 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 10h · restarts 0 · CPU 13.5% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 0b20abd (code 00e5eba) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 11-01 00:07 UTC (0m ago) · HEAD last moved 10-31 23:55 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 00:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 00:05 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-01 00:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 00:07 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f25eb650a783 · Lab f25eb650a783 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 00:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T00:08:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"00e5eba","commit":"0b20abd","head_moved":"2026-10-31T23:55:48+00:00","last_fetch":"2026-11-01T00:07:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.2,"restarts":16,"service":"analyzer","state":"running","uptime_s":7308},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1150959},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.4,"restarts":51,"service":"dashboard","state":"running","uptime_s":7352},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.0,"restarts":0,"service":"db","state":"running","uptime_s":1150959},{"commit":null,"cpu_pct":48.77,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":461.8,"restarts":11,"service":"harvester","state":"running","uptime_s":4246},{"commit":null,"cpu_pct":1.15,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":7392},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":124.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":7404},{"commit":null,"cpu_pct":138.1,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":999.8,"restarts":16,"service":"research","state":"running","uptime_s":7375},{"commit":"efc9857b8379","cpu_pct":13.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.6,"restarts":0,"service":"trader","state":"running","uptime_s":470425}],"cron":{"lab_ops":{"at":"2026-11-01T00:07:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T00:05:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-01T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T00:07:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f25eb650a783","bundle_pending":null,"lab_bundle":"f25eb650a783","last_ok":"2026-11-01T00:07:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
