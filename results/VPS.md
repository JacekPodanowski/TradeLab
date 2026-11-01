# VPS · 2026-11-01 17:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 15m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 16m · restarts 53 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 1h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 1h 3m · restarts 20 · CPU 2.9% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1h 16m · restarts 2 · CPU 0.7% · mem 68 MiB of 192 MiB (36%)
- **lab-sync** running · up 1h 16m · restarts 2 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 1h 15m · restarts 2 · CPU 0.0% · mem 409 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 1h 36m · restarts 0 · CPU 1.8% · mem 176 MiB of 512 MiB (34%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ b2e4672 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 17:56 UTC (0m ago) · HEAD last moved 11-01 17:44 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 17:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 17:55 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 11-01 17:07 UTC (49m ago), exit 0, 3.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 17:56 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 17:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T17:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"b2e4672","head_moved":"2026-11-01T17:44:19+00:00","last_fetch":"2026-11-01T17:56:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":4556},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1215099},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":4574},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.9,"restarts":0,"service":"db","state":"running","uptime_s":1215099},{"commit":null,"cpu_pct":2.93,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":422.1,"restarts":20,"service":"harvester","state":"running","uptime_s":3816},{"commit":null,"cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":4608},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":4572},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":409.2,"restarts":2,"service":"research","state":"running","uptime_s":4544},{"commit":"efc9857b8379","cpu_pct":1.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":176.0,"restarts":0,"service":"trader","state":"running","uptime_s":5765}],"cron":{"lab_ops":{"at":"2026-11-01T17:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T17:55:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-11-01T17:07:05+00:00","exit":0,"seconds":3.5}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T17:56:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T17:56:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
