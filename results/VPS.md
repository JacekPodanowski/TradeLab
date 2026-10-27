# VPS · 2026-10-27 05:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 11m · restarts 4 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 14m · restarts 39 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 13h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 40m · restarts 136 · CPU 4.4% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 3h 14m · restarts 4 · CPU 0.4% · mem 68 MiB of 192 MiB (35%)
- **lab-sync** running · up 3h 14m · restarts 4 · CPU 0.0% · mem 133 MiB of 256 MiB (52%)
- **research** running · up 3h 13m · restarts 4 · CPU 0.0% · mem 495 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 15h 59m · restarts 0 · CPU 35.1% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.6 of 95.8 GB used

## Checkout
- main @ a8a9253 (code 7b0a69d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-27 05:26 UTC (0m ago) · HEAD last moved 10-27 05:20 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 05:26 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-27 05:25 UTC (1m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-27 05:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 05:26 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 05:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T05:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7b0a69d","commit":"a8a9253","head_moved":"2026-10-27T05:20:55+00:00","last_fetch":"2026-10-27T05:26:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":11465},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":738099},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":39,"service":"dashboard","state":"running","uptime_s":11651},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":738099},{"commit":null,"cpu_pct":4.37,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":377.8,"restarts":136,"service":"harvester","state":"running","uptime_s":2434},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":11652},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":11658},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":494.7,"restarts":4,"service":"research","state":"running","uptime_s":11634},{"commit":"efc9857b8379","cpu_pct":35.09,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.5,"restarts":0,"service":"trader","state":"running","uptime_s":57565}],"cron":{"lab_ops":{"at":"2026-10-27T05:26:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-27T05:25:06+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-27T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T05:26:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T05:26:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
