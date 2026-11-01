# VPS · 2026-11-01 17:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 42m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 43m · restarts 53 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 0h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 30m · restarts 20 · CPU 9.2% · mem 432 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 43m · restarts 2 · CPU 1.2% · mem 68 MiB of 192 MiB (36%)
- **lab-sync** running · up 43m · restarts 2 · CPU 107.8% · mem 111 MiB of 256 MiB (44%)
- **research** running · up 42m · restarts 2 · CPU 0.0% · mem 400 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 1h 3m · restarts 0 · CPU 1.4% · mem 176 MiB of 512 MiB (34%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.8 of 95.8 GB used

## Checkout
- main @ d2654dd (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-01 17:23 UTC (0m ago) · HEAD last moved 11-01 17:12 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 17:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 17:20 UTC (4m ago), exit 0, 2.3 s
- trader_autodeploy: last 11-01 17:07 UTC (17m ago), exit 0, 3.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 17:24 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 17:22 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T17:24:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"d2654dd","head_moved":"2026-11-01T17:12:32+00:00","last_fetch":"2026-11-01T17:23:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":2578},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1213122},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":2597},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.9,"restarts":0,"service":"db","state":"running","uptime_s":1213122},{"commit":null,"cpu_pct":9.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":432.2,"restarts":20,"service":"harvester","state":"running","uptime_s":1839},{"commit":null,"cpu_pct":1.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":2630},{"commit":null,"cpu_pct":107.79,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":2594},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":399.6,"restarts":2,"service":"research","state":"running","uptime_s":2566},{"commit":"efc9857b8379","cpu_pct":1.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":176.2,"restarts":0,"service":"trader","state":"running","uptime_s":3787}],"cron":{"lab_ops":{"at":"2026-11-01T17:23:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T17:20:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-11-01T17:07:05+00:00","exit":0,"seconds":3.5}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T17:22:11+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T17:24:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
