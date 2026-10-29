# VPS · 2026-10-29 20:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22h 22m · restarts 15 · CPU 0.0% · mem 99 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 11d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22h 25m · restarts 50 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 11d 4h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 1h 28m · restarts 8 · CPU 2.7% · mem 387 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 22h 26m · restarts 15 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 22h 26m · restarts 15 · CPU 0.0% · mem 169 MiB of 320 MiB (53%)
- **research** running · up 22h 25m · restarts 15 · CPU 0.0% · mem 639 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 3.0% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.1 of 95.8 GB used

## Checkout
- main @ 54deb15 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-29 20:40 UTC (0m ago) · HEAD last moved 10-29 20:26 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 20:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 20:40 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-29 20:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 20:40 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 20:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T20:41:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"54deb15","head_moved":"2026-10-29T20:26:22+00:00","last_fetch":"2026-10-29T20:40:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":99.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":80570},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":965738},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":80747},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.1,"restarts":0,"service":"db","state":"running","uptime_s":965738},{"commit":null,"cpu_pct":2.7,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":387.1,"restarts":8,"service":"harvester","state":"running","uptime_s":5323},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.8,"restarts":15,"service":"lab-api","state":"running","uptime_s":80785},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":169.3,"restarts":15,"service":"lab-sync","state":"running","uptime_s":80800},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":639.3,"restarts":15,"service":"research","state":"running","uptime_s":80746},{"commit":"efc9857b8379","cpu_pct":3.05,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":285204}],"cron":{"lab_ops":{"at":"2026-10-29T20:40:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T20:40:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-29T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T20:40:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T20:40:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
