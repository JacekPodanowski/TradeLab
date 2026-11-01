# VPS · 2026-11-01 23:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 34m · restarts 2 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 6h · restarts 0 · CPU 6.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 35m · restarts 53 · CPU 0.9% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 6h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (39%)
- **harvester** running · up 6h 22m · restarts 20 · CPU 4.0% · mem 418 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 6h 35m · restarts 2 · CPU 1.3% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 6h 35m · restarts 2 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 6h 34m · restarts 2 · CPU 0.0% · mem 477 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 6h 55m · restarts 0 · CPU 4.2% · mem 179 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.6 of 95.8 GB used

## Checkout
- main @ 5da791e (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 23:15 UTC (0m ago) · HEAD last moved 11-01 23:00 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 23:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 23:15 UTC (0m ago), exit 0, 3.8 s
- trader_autodeploy: last 11-01 23:07 UTC (8m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 23:15 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 23:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T23:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"5da791e","head_moved":"2026-11-01T23:00:33+00:00","last_fetch":"2026-11-01T23:15:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":23697},{"commit":null,"cpu_pct":6.64,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1234240},{"commit":null,"cpu_pct":0.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":23715},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.4,"restarts":0,"service":"db","state":"running","uptime_s":1234240},{"commit":null,"cpu_pct":4.05,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":418.4,"restarts":20,"service":"harvester","state":"running","uptime_s":22957},{"commit":null,"cpu_pct":1.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":23749},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":23713},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":477.4,"restarts":2,"service":"research","state":"running","uptime_s":23685},{"commit":"efc9857b8379","cpu_pct":4.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":179.2,"restarts":0,"service":"trader","state":"running","uptime_s":24906}],"cron":{"lab_ops":{"at":"2026-11-01T23:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T23:15:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-11-01T23:07:07+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T23:15:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T23:15:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
