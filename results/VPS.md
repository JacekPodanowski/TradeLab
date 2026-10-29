# VPS · 2026-10-29 12:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 13h 56m · restarts 15 · CPU 0.0% · mem 91 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 13h 59m · restarts 50 · CPU 0.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 10d 19h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 34m · restarts 3 · CPU 15.3% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 14h 0m · restarts 15 · CPU 0.2% · mem 67 MiB of 192 MiB (35%)
- **lab-sync** running · up 14h 0m · restarts 15 · CPU 0.1% · mem 149 MiB of 320 MiB (47%)
- **research** running · up 13h 59m · restarts 15 · CPU 107.7% · mem 834 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 2d 22h · restarts 0 · CPU 113.6% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.9 of 95.8 GB used

## Checkout
- main @ b65c246 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-29 12:14 UTC (0m ago) · HEAD last moved 10-29 12:04 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 12:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 12:15 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-29 12:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 12:14 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 12:13 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T12:15:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"b65c246","head_moved":"2026-10-29T12:04:46+00:00","last_fetch":"2026-10-29T12:14:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":91.1,"restarts":15,"service":"analyzer","state":"running","uptime_s":50212},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":935380},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":50388},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.4,"restarts":0,"service":"db","state":"running","uptime_s":935380},{"commit":null,"cpu_pct":15.31,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":384.4,"restarts":3,"service":"harvester","state":"running","uptime_s":2040},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.7,"restarts":15,"service":"lab-api","state":"running","uptime_s":50427},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":149.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":50441},{"commit":null,"cpu_pct":107.66,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":834.1,"restarts":15,"service":"research","state":"running","uptime_s":50387},{"commit":"efc9857b8379","cpu_pct":113.58,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":254845}],"cron":{"lab_ops":{"at":"2026-10-29T12:14:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T12:15:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-29T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T12:13:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T12:14:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
