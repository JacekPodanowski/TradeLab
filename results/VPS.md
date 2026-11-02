# VPS · 2026-11-02 02:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 30m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 31m · restarts 53 · CPU 0.2% · mem 73 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 9h 18m · restarts 20 · CPU 8.9% · mem 409 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 9h 31m · restarts 2 · CPU 0.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 9h 31m · restarts 2 · CPU 0.0% · mem 143 MiB of 512 MiB (28%)
- **research** running · up 9h 30m · restarts 2 · CPU 0.0% · mem 557 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 9h 51m · restarts 0 · CPU 6.4% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.3 of 95.8 GB used

## Checkout
- main @ 5fc95fc (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-02 02:11 UTC (0m ago) · HEAD last moved 11-02 02:07 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 02:11 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-02 02:10 UTC (1m ago), exit 0, 3.7 s
- trader_autodeploy: last 11-02 02:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 02:11 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 02:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T02:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"5fc95fc","head_moved":"2026-11-02T02:07:44+00:00","last_fetch":"2026-11-02T02:11:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":34256},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1244799},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":34275},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1244799},{"commit":null,"cpu_pct":8.95,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":408.8,"restarts":20,"service":"harvester","state":"running","uptime_s":33516},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":34308},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":142.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":34272},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":557.2,"restarts":2,"service":"research","state":"running","uptime_s":34244},{"commit":"efc9857b8379","cpu_pct":6.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":35465}],"cron":{"lab_ops":{"at":"2026-11-02T02:11:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-02T02:10:05+00:00","exit":0,"seconds":3.7},"trader_autodeploy":{"at":"2026-11-02T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T02:11:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T02:11:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
