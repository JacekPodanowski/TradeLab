# VPS · 2026-11-01 11:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 13h 33m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 13h 34m · restarts 51 · CPU 0.2% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 19h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 3m · restarts 16 · CPU 38.2% · mem 373 MiB of 1152 MiB (32%)
- **lab-api** running (healthy) · up 13h 35m · restarts 16 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 13h 35m · restarts 16 · CPU 0.0% · mem 154 MiB of 512 MiB (30%)
- **research** running · up 13h 34m · restarts 16 · CPU 0.0% · mem 888 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 5d 22h · restarts 0 · CPU 28.4% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.4 of 95.8 GB used

## Checkout
- main @ f4ba201 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 11:39 UTC (0m ago) · HEAD last moved 11-01 11:31 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 11:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 11:40 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 11-01 11:07 UTC (32m ago), exit 0, 7.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 11:39 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 11:38 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T11:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"f4ba201","head_moved":"2026-11-01T11:31:49+00:00","last_fetch":"2026-11-01T11:39:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":48829},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1192480},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.2,"restarts":51,"service":"dashboard","state":"running","uptime_s":48873},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":32.0,"restarts":0,"service":"db","state":"running","uptime_s":1192480},{"commit":null,"cpu_pct":38.17,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":372.6,"restarts":16,"service":"harvester","state":"running","uptime_s":184},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":48913},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":153.9,"restarts":16,"service":"lab-sync","state":"running","uptime_s":48925},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":888.2,"restarts":16,"service":"research","state":"running","uptime_s":48896},{"commit":"efc9857b8379","cpu_pct":28.35,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.2,"restarts":0,"service":"trader","state":"running","uptime_s":511946}],"cron":{"lab_ops":{"at":"2026-11-01T11:39:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T11:40:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-11-01T11:07:09+00:00","exit":0,"seconds":7.4}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T11:38:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T11:39:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
