# VPS · 2026-11-01 16:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 53 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1h 28m · restarts 19 · CPU 3.0% · mem 430 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 10m · restarts 2 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 2 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 9m · restarts 2 · CPU 0.1% · mem 898 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 30m · restarts 0 · CPU 3.9% · mem 97 MiB of 512 MiB (19%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ ac7311e (code 5dc714a) · behind main 0 (as of the last fetch) · 22 changed tracked file(s)
- last fetch 11-01 16:50 UTC (0m ago) · HEAD last moved 11-01 16:40 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 16:50 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-01 16:50 UTC (1m ago), exit 0, 0.6 s
- trader_autodeploy: last 11-01 16:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 16:50 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 16:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T16:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":22,"code_commit":"5dc714a","commit":"ac7311e","head_moved":"2026-11-01T16:40:59+00:00","last_fetch":"2026-11-01T16:50:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":596},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1211139},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":1211139},{"commit":null,"cpu_pct":3.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":429.5,"restarts":19,"service":"harvester","state":"running","uptime_s":5282},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":648},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":612},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":898.4,"restarts":2,"service":"research","state":"running","uptime_s":584},{"commit":"efc9857b8379","cpu_pct":3.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":96.7,"restarts":0,"service":"trader","state":"running","uptime_s":1805}],"cron":{"lab_ops":{"at":"2026-11-01T16:50:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-01T16:50:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-11-01T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T16:50:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T16:50:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
