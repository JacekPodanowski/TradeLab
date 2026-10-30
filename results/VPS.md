# VPS · 2026-10-30 01:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 3h · restarts 15 · CPU 0.0% · mem 168 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 3h · restarts 50 · CPU 0.3% · mem 59 MiB of 256 MiB (23%)
- **db** running (healthy) · up 11d 9h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 17m · restarts 12 · CPU 79.9% · mem 484 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 1d 3h · restarts 15 · CPU 0.3% · mem 56 MiB of 192 MiB (29%)
- **lab-sync** running · up 1d 3h · restarts 15 · CPU 0.0% · mem 172 MiB of 320 MiB (54%)
- **research** running · up 1d 3h · restarts 15 · CPU 0.0% · mem 634 MiB of 4096 MiB (15%)
- **trader** running (healthy) · up 3d 12h · restarts 0 · CPU 18.9% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.9 of 95.8 GB used

## Checkout
- main @ 5d03099 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 01:37 UTC (0m ago) · HEAD last moved 10-30 01:25 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 01:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 01:35 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-30 01:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 01:37 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 09861fa2346a · Lab 09861fa2346a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 01:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T01:38:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"5d03099","head_moved":"2026-10-30T01:25:57+00:00","last_fetch":"2026-10-30T01:37:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":168.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":98391},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":983558},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":98567},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":983558},{"commit":null,"cpu_pct":79.87,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":483.6,"restarts":12,"service":"harvester","state":"running","uptime_s":1043},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":55.7,"restarts":15,"service":"lab-api","state":"running","uptime_s":98606},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":171.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":98620},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":634.3,"restarts":15,"service":"research","state":"running","uptime_s":98566},{"commit":"efc9857b8379","cpu_pct":18.95,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.6,"restarts":0,"service":"trader","state":"running","uptime_s":303024}],"cron":{"lab_ops":{"at":"2026-10-30T01:37:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T01:35:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-30T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T01:37:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"09861fa2346a","bundle_pending":null,"lab_bundle":"09861fa2346a","last_ok":"2026-10-30T01:37:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
