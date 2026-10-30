# VPS · 2026-10-30 00:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 2h · restarts 50 · CPU 2.0% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 11d 7h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 38m · restarts 11 · CPU 166.2% · mem 493 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 1d 2h · restarts 15 · CPU 9.4% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 170 MiB of 320 MiB (53%)
- **research** running · up 1d 2h · restarts 15 · CPU 118.7% · mem 1121 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 3d 10h · restarts 0 · CPU 131.8% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.9 of 95.8 GB used

## Checkout
- main @ a25a681 (code 8e000b2) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-30 00:20 UTC (0m ago) · HEAD last moved 10-30 00:06 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 00:20 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 00:20 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-30 00:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 00:20 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader cb3cc27a0c7d · Lab cb3cc27a0c7d · the same

## Research
- ON (default: default on) · queue 26 task(s), about 0.0 h · status 10-30 00:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T00:21:01+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"8e000b2","commit":"a25a681","head_moved":"2026-10-30T00:06:56+00:00","last_fetch":"2026-10-30T00:20:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":93770},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":978938},{"commit":null,"cpu_pct":2.0,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":93947},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.8,"restarts":0,"service":"db","state":"running","uptime_s":978938},{"commit":null,"cpu_pct":166.25,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":492.9,"restarts":11,"service":"harvester","state":"running","uptime_s":2288},{"commit":null,"cpu_pct":9.37,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":93985},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":170.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":94000},{"commit":null,"cpu_pct":118.74,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1121.3,"restarts":15,"service":"research","state":"running","uptime_s":93946},{"commit":"efc9857b8379","cpu_pct":131.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":298404}],"cron":{"lab_ops":{"at":"2026-10-30T00:20:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T00:20:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-30T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":26,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T00:20:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb3cc27a0c7d","bundle_pending":null,"lab_bundle":"cb3cc27a0c7d","last_ok":"2026-10-30T00:20:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
