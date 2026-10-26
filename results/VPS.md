# VPS · 2026-10-26 07:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 12 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9m · restarts 34 · CPU 0.3% · mem 66 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 15h · restarts 0 · CPU 3.5% · mem 25 MiB of 128 MiB (20%)
- **harvester** running · up 7m · restarts 106 · CPU 1.9% · mem 435 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 9m · restarts 12 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 12 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 9m · restarts 12 · CPU 102.0% · mem 1619 MiB of 6144 MiB (26%)
- **trader** running (healthy) · up 3d 21h · restarts 0 · CPU 6.9% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.8 of 95.8 GB used

## Checkout
- main @ 3e3bd60 (code 10631ff) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-26 07:39 UTC (0m ago) · HEAD last moved 10-26 07:30 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 10631ff · dashboard 10631ff · lab-api 10631ff · lab-sync 10631ff · research 10631ff · trader efc9857 · main's code 10631ff

## Cron
- lab_ops: last 10-26 07:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 07:40 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-26 07:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 07:39 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 273 task(s), about 0.1 h · status 10-26 07:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T07:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"10631ff","commit":"3e3bd60","head_moved":"2026-10-26T07:30:07+00:00","last_fetch":"2026-10-26T07:39:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"10631ff","dashboard":"10631ff","lab-api":"10631ff","lab-sync":"10631ff","research":"10631ff","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":12,"service":"analyzer","state":"running","uptime_s":550},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":659680},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.7,"restarts":34,"service":"dashboard","state":"running","uptime_s":574},{"commit":null,"cpu_pct":3.48,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.3,"restarts":0,"service":"db","state":"running","uptime_s":659680},{"commit":null,"cpu_pct":1.85,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":434.7,"restarts":106,"service":"harvester","state":"running","uptime_s":470},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":12,"service":"lab-api","state":"running","uptime_s":564},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.5,"restarts":12,"service":"lab-sync","state":"running","uptime_s":608},{"commit":null,"cpu_pct":102.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":1618.9,"restarts":12,"service":"research","state":"running","uptime_s":585},{"commit":"efc9857b8379","cpu_pct":6.88,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":213.5,"restarts":0,"service":"trader","state":"running","uptime_s":335896}],"cron":{"lab_ops":{"at":"2026-10-26T07:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T07:40:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-26T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":273,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T07:40:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T07:39:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
