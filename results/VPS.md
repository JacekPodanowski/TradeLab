# VPS · 2026-11-01 22:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 12m · restarts 2 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 13m · restarts 53 · CPU 0.2% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 6h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (39%)
- **harvester** running · up 6h 0m · restarts 20 · CPU 2.6% · mem 416 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 6h 13m · restarts 2 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 6h 13m · restarts 2 · CPU 0.0% · mem 133 MiB of 256 MiB (52%)
- **research** running · up 6h 12m · restarts 2 · CPU 0.0% · mem 488 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 6h 33m · restarts 0 · CPU 1.9% · mem 178 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.6 of 95.8 GB used

## Checkout
- main @ fbcccee (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 22:53 UTC (0m ago) · HEAD last moved 11-01 22:44 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 22:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 22:50 UTC (4m ago), exit 0, 1.6 s
- trader_autodeploy: last 11-01 22:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 22:53 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 22:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T22:54:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"fbcccee","head_moved":"2026-11-01T22:44:32+00:00","last_fetch":"2026-11-01T22:53:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":22376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1232920},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":22395},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.4,"restarts":0,"service":"db","state":"running","uptime_s":1232920},{"commit":null,"cpu_pct":2.58,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":416.4,"restarts":20,"service":"harvester","state":"running","uptime_s":21637},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":22429},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":22393},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":488.4,"restarts":2,"service":"research","state":"running","uptime_s":22364},{"commit":"efc9857b8379","cpu_pct":1.93,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":178.0,"restarts":0,"service":"trader","state":"running","uptime_s":23586}],"cron":{"lab_ops":{"at":"2026-11-01T22:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T22:50:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-11-01T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T22:54:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T22:53:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
