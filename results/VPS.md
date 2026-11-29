# VPS · 2026-11-29 23:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 30m · restarts 0 · CPU 103.0% · mem 251 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 42d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 28d 7h · restarts 53 · CPU 0.3% · mem 35 MiB of 320 MiB (11%)
- **db** running (healthy) · up 42d 7h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 19d 5h · restarts 30 · CPU 0.0% · mem 6 MiB of 1344 MiB (0%)
- **lab-api** running (healthy) · up 1h 30m · restarts 0 · CPU 0.3% · mem 71 MiB of 192 MiB (37%)
- **lab-sync** running · up 1h 30m · restarts 0 · CPU 0.0% · mem 133 MiB of 256 MiB (52%)
- **research** running · up 1h 30m · restarts 0 · CPU 103.2% · mem 788 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 1h 30m · restarts 0 · CPU 6.8% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 52.3 of 95.8 GB used

## Checkout
- main @ 77a2847 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-29 23:45 UTC (0m ago) · HEAD last moved 11-29 23:34 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-29 23:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-29 23:45 UTC (1m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-29 23:07 UTC (38m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-29 23:45 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f6baa5889d4c · Lab f6baa5889d4c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-29 23:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-29T23:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"77a2847","head_moved":"2026-11-29T23:34:44+00:00","last_fetch":"2026-11-29T23:45:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":103.01,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.1,"restarts":0,"service":"analyzer","state":"running","uptime_s":5440},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3655240},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":35.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2444715},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.8,"restarts":0,"service":"db","state":"running","uptime_s":3655240},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":5.6,"restarts":30,"service":"harvester","state":"running","uptime_s":1661299},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":70.7,"restarts":0,"service":"lab-api","state":"running","uptime_s":5440},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":133.3,"restarts":0,"service":"lab-sync","state":"running","uptime_s":5440},{"commit":null,"cpu_pct":103.2,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":788.0,"restarts":0,"service":"research","state":"running","uptime_s":5440},{"commit":"efc9857b8379","cpu_pct":6.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.2,"restarts":0,"service":"trader","state":"running","uptime_s":5440}],"cron":{"lab_ops":{"at":"2026-11-29T23:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-29T23:45:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-29T23:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":52.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-29T23:45:29+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6baa5889d4c","bundle_pending":null,"lab_bundle":"f6baa5889d4c","last_ok":"2026-11-29T23:45:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
