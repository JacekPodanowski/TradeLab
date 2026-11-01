# VPS · 2026-11-01 16:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 1 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 52 · CPU 1.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1h 17m · restarts 19 · CPU 13.0% · mem 430 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 9m · restarts 1 · CPU 0.8% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 9m · restarts 1 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 8m · restarts 1 · CPU 131.0% · mem 1470 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 19m · restarts 0 · CPU 56.9% · mem 97 MiB of 512 MiB (19%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.0 of 95.8 GB used

## Checkout
- main @ 5dc714a (code 5dc714a) · behind main 0 (as of the last fetch) · 21 changed tracked file(s)
- last fetch 11-01 16:39 UTC (0m ago) · HEAD last moved 11-01 16:39 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer afc8b11 · dashboard afc8b11 · lab-api afc8b11 · lab-sync afc8b11 · research afc8b11 · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 16:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 16:40 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-01 16:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 16:39 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 22 task(s), about 0.0 h · status 11-01 16:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T16:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":21,"code_commit":"5dc714a","commit":"5dc714a","head_moved":"2026-11-01T16:39:46+00:00","last_fetch":"2026-11-01T16:39:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"afc8b11","dashboard":"afc8b11","lab-api":"afc8b11","lab-sync":"afc8b11","research":"afc8b11","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":1,"service":"analyzer","state":"running","uptime_s":540},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1210480},{"commit":null,"cpu_pct":1.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.0,"restarts":52,"service":"dashboard","state":"running","uptime_s":560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":1210480},{"commit":null,"cpu_pct":13.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":429.5,"restarts":19,"service":"harvester","state":"running","uptime_s":4622},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":1,"service":"lab-api","state":"running","uptime_s":597},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.2,"restarts":1,"service":"lab-sync","state":"running","uptime_s":544},{"commit":null,"cpu_pct":131.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1470.5,"restarts":1,"service":"research","state":"running","uptime_s":500},{"commit":"efc9857b8379","cpu_pct":56.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":96.7,"restarts":0,"service":"trader","state":"running","uptime_s":1146}],"cron":{"lab_ops":{"at":"2026-11-01T16:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T16:40:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-01T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":22,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T16:39:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T16:39:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
