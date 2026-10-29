# VPS · 2026-10-29 23:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 1h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 1h · restarts 50 · CPU 6.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 11d 7h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 5m · restarts 11 · CPU 2.8% · mem 410 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 1h · restarts 15 · CPU 0.2% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 1h · restarts 15 · CPU 0.0% · mem 181 MiB of 320 MiB (56%)
- **research** running · up 1d 1h · restarts 15 · CPU 0.0% · mem 645 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 10h · restarts 0 · CPU 3.9% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.2 of 95.8 GB used

## Checkout
- main @ 2620b91 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-29 23:47 UTC (0m ago) · HEAD last moved 10-29 23:35 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 23:47 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 23:45 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-29 23:07 UTC (40m ago), exit 0, 5.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 23:47 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 23:48 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T23:48:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"2620b91","head_moved":"2026-10-29T23:35:16+00:00","last_fetch":"2026-10-29T23:47:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.9,"restarts":15,"service":"analyzer","state":"running","uptime_s":91791},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":976959},{"commit":null,"cpu_pct":6.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":91968},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.1,"restarts":0,"service":"db","state":"running","uptime_s":976959},{"commit":null,"cpu_pct":2.75,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":410.5,"restarts":11,"service":"harvester","state":"running","uptime_s":309},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":15,"service":"lab-api","state":"running","uptime_s":92006},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":180.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":92021},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":644.6,"restarts":15,"service":"research","state":"running","uptime_s":91967},{"commit":"efc9857b8379","cpu_pct":3.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.5,"restarts":0,"service":"trader","state":"running","uptime_s":296425}],"cron":{"lab_ops":{"at":"2026-10-29T23:47:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T23:45:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-29T23:07:07+00:00","exit":0,"seconds":5.6}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T23:48:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T23:47:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
