# VPS · 2026-10-29 12:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 14h 7m · restarts 15 · CPU 0.0% · mem 91 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 20h · restarts 0 · CPU 4.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 14h 10m · restarts 50 · CPU 0.7% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 10d 20h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 45m · restarts 3 · CPU 8.7% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 14h 11m · restarts 15 · CPU 0.8% · mem 67 MiB of 192 MiB (35%)
- **lab-sync** running · up 14h 11m · restarts 15 · CPU 0.1% · mem 149 MiB of 320 MiB (47%)
- **research** running · up 14h 10m · restarts 15 · CPU 90.4% · mem 604 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 2d 22h · restarts 0 · CPU 3.9% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 38.9 of 95.8 GB used

## Checkout
- main @ 5f04ecb (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-29 12:25 UTC (0m ago) · HEAD last moved 10-29 12:20 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 12:25 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-29 12:25 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-29 12:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 12:25 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 12:24 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T12:26:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"5f04ecb","head_moved":"2026-10-29T12:20:28+00:00","last_fetch":"2026-10-29T12:25:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":90.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":50872},{"commit":null,"cpu_pct":4.22,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":936040},{"commit":null,"cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":51049},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":936040},{"commit":null,"cpu_pct":8.66,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":383.8,"restarts":3,"service":"harvester","state":"running","uptime_s":2701},{"commit":null,"cpu_pct":0.84,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.6,"restarts":15,"service":"lab-api","state":"running","uptime_s":51087},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":149.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":51102},{"commit":null,"cpu_pct":90.37,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":604.3,"restarts":15,"service":"research","state":"running","uptime_s":51048},{"commit":"efc9857b8379","cpu_pct":3.93,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.4,"restarts":0,"service":"trader","state":"running","uptime_s":255506}],"cron":{"lab_ops":{"at":"2026-10-29T12:25:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-29T12:25:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-29T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":38.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T12:24:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T12:25:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
