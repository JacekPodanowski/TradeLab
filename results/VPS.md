# VPS · 2026-11-01 17:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 53 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 8m · restarts 20 · CPU 4.7% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 21m · restarts 2 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 2 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 20m · restarts 2 · CPU 109.3% · mem 586 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 41m · restarts 0 · CPU 1.7% · mem 178 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ 333a8d9 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 17:02 UTC (0m ago) · HEAD last moved 11-01 16:56 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 17:01 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-01 17:00 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 11-01 16:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 17:01 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 17:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T17:02:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"333a8d9","head_moved":"2026-11-01T16:56:45+00:00","last_fetch":"2026-11-01T17:02:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":1257},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1211800},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":1276},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":1211800},{"commit":null,"cpu_pct":4.68,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.5,"restarts":20,"service":"harvester","state":"running","uptime_s":517},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":1309},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":97.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":1273},{"commit":null,"cpu_pct":109.32,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":585.8,"restarts":2,"service":"research","state":"running","uptime_s":1245},{"commit":"efc9857b8379","cpu_pct":1.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":178.3,"restarts":0,"service":"trader","state":"running","uptime_s":2466}],"cron":{"lab_ops":{"at":"2026-11-01T17:01:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-01T17:00:05+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-11-01T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T17:01:31+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T17:01:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
