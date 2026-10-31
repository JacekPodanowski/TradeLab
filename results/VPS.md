# VPS · 2026-10-31 14:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 16h · restarts 15 · CPU 0.0% · mem 202 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 22h · restarts 0 · CPU 8.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 16h · restarts 50 · CPU 0.3% · mem 92 MiB of 256 MiB (36%)
- **db** running (healthy) · up 12d 22h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 53m · restarts 5 · CPU 9.1% · mem 444 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 2d 16h · restarts 15 · CPU 0.2% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 16h · restarts 15 · CPU 0.0% · mem 266 MiB of 384 MiB (69%)
- **research** running · up 2d 16h · restarts 15 · CPU 103.0% · mem 1183 MiB of 4096 MiB (29%)
- **trader** running (healthy) · up 5d 1h · restarts 0 · CPU 0.7% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ 74fcbe4 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 14:47 UTC (0m ago) · HEAD last moved 10-31 14:34 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 14:47 UTC (1m ago), exit 0, 1.1 s
- lab_watchdog: last 10-31 14:45 UTC (2m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-31 14:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 14:47 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 14:47 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T14:48:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"74fcbe4","head_moved":"2026-10-31T14:34:43+00:00","last_fetch":"2026-10-31T14:47:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":202.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":232191},{"commit":null,"cpu_pct":8.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1117358},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":91.7,"restarts":50,"service":"dashboard","state":"running","uptime_s":232367},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.0,"restarts":0,"service":"db","state":"running","uptime_s":1117358},{"commit":null,"cpu_pct":9.1,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":443.9,"restarts":5,"service":"harvester","state":"running","uptime_s":3208},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":232406},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":265.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":232420},{"commit":null,"cpu_pct":102.96,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1182.7,"restarts":15,"service":"research","state":"running","uptime_s":232366},{"commit":"efc9857b8379","cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.3,"restarts":0,"service":"trader","state":"running","uptime_s":436824}],"cron":{"lab_ops":{"at":"2026-10-31T14:47:02+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-31T14:45:06+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-31T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T14:47:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T14:47:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
