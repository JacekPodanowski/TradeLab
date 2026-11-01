# VPS · 2026-11-01 19:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 5m · restarts 2 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 14d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 6m · restarts 53 · CPU 0.4% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 3h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 2h 53m · restarts 20 · CPU 1.2% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 3h 6m · restarts 2 · CPU 0.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 3h 6m · restarts 2 · CPU 0.0% · mem 129 MiB of 256 MiB (50%)
- **research** running · up 3h 5m · restarts 2 · CPU 0.0% · mem 440 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 3h 26m · restarts 0 · CPU 0.9% · mem 177 MiB of 512 MiB (34%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.9 of 95.8 GB used

## Checkout
- main @ 52420d6 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 19:46 UTC (0m ago) · HEAD last moved 11-01 19:35 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 19:46 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 19:45 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-01 19:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 19:46 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 19:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T19:47:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"52420d6","head_moved":"2026-11-01T19:35:11+00:00","last_fetch":"2026-11-01T19:46:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":11156},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1221699},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":11175},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.8,"restarts":0,"service":"db","state":"running","uptime_s":1221699},{"commit":null,"cpu_pct":1.19,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.3,"restarts":20,"service":"harvester","state":"running","uptime_s":10416},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":11208},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":11172},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":439.5,"restarts":2,"service":"research","state":"running","uptime_s":11144},{"commit":"efc9857b8379","cpu_pct":0.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":176.6,"restarts":0,"service":"trader","state":"running","uptime_s":12365}],"cron":{"lab_ops":{"at":"2026-11-01T19:46:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T19:45:04+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-01T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T19:46:29+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T19:46:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
