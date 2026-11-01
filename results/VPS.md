# VPS · 2026-11-01 22:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 39m · restarts 2 · CPU 0.0% · mem 175 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 40m · restarts 53 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 5h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 5h 27m · restarts 20 · CPU 3.1% · mem 450 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 5h 40m · restarts 2 · CPU 0.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 5h 40m · restarts 2 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 5h 39m · restarts 2 · CPU 0.0% · mem 473 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 6h 0m · restarts 0 · CPU 5.3% · mem 181 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.2 of 95.8 GB used

## Checkout
- main @ db4ac7f (code 5dc714a) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 11-01 22:20 UTC (0m ago) · HEAD last moved 11-01 22:12 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 22:20 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-01 22:20 UTC (0m ago), exit 0, 2.7 s
- trader_autodeploy: last 11-01 22:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 22:20 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 22:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T22:21:04+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"5dc714a","commit":"db4ac7f","head_moved":"2026-11-01T22:12:57+00:00","last_fetch":"2026-11-01T22:20:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":20397},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1230941},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":20416},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.6,"restarts":0,"service":"db","state":"running","uptime_s":1230941},{"commit":null,"cpu_pct":3.07,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":449.6,"restarts":20,"service":"harvester","state":"running","uptime_s":19658},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":20450},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":20414},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":473.1,"restarts":2,"service":"research","state":"running","uptime_s":20386},{"commit":"efc9857b8379","cpu_pct":5.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":180.9,"restarts":0,"service":"trader","state":"running","uptime_s":21607}],"cron":{"lab_ops":{"at":"2026-11-01T22:20:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-01T22:20:05+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-11-01T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T22:20:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T22:20:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
