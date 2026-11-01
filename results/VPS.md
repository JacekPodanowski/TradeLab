# VPS · 2026-11-01 23:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 45m · restarts 2 · CPU 0.0% · mem 173 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 7h · restarts 0 · CPU 6.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 46m · restarts 53 · CPU 0.3% · mem 74 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 7h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (39%)
- **harvester** running · up 6h 33m · restarts 20 · CPU 10.2% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 6h 46m · restarts 2 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 6h 46m · restarts 2 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 6h 45m · restarts 2 · CPU 0.0% · mem 478 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 7h 6m · restarts 0 · CPU 3.6% · mem 179 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.6 of 95.8 GB used

## Checkout
- main @ 2ed192f (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-01 23:26 UTC (0m ago) · HEAD last moved 11-01 23:16 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 23:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 23:25 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-01 23:07 UTC (19m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 23:26 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 23:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T23:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"2ed192f","head_moved":"2026-11-01T23:16:21+00:00","last_fetch":"2026-11-01T23:26:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":172.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":24356},{"commit":null,"cpu_pct":5.96,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1234899},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":24375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.4,"restarts":0,"service":"db","state":"running","uptime_s":1234899},{"commit":null,"cpu_pct":10.15,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.5,"restarts":20,"service":"harvester","state":"running","uptime_s":23617},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":24408},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":24372},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":477.8,"restarts":2,"service":"research","state":"running","uptime_s":24344},{"commit":"efc9857b8379","cpu_pct":3.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":179.0,"restarts":0,"service":"trader","state":"running","uptime_s":25565}],"cron":{"lab_ops":{"at":"2026-11-01T23:26:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T23:25:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-01T23:07:07+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T23:26:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T23:26:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
