# VPS · 2026-10-30 23:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 1h · restarts 15 · CPU 0.0% · mem 205 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 1h · restarts 50 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **db** running (healthy) · up 12d 7h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (29%)
- **harvester** running · up 27m · restarts 25 · CPU 2.8% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2d 1h · restarts 15 · CPU 0.3% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 1h · restarts 15 · CPU 0.0% · mem 207 MiB of 320 MiB (65%)
- **research** running · up 2d 1h · restarts 15 · CPU 101.3% · mem 1008 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 4d 10h · restarts 0 · CPU 2.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 16cf8c9 (code 8e000b2) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-30 23:36 UTC (0m ago) · HEAD last moved 10-30 23:24 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 23:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 23:35 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-30 23:07 UTC (29m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 23:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 23:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T23:37:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"8e000b2","commit":"16cf8c9","head_moved":"2026-10-30T23:24:51+00:00","last_fetch":"2026-10-30T23:36:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.1,"restarts":15,"service":"analyzer","state":"running","uptime_s":177531},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1062698},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":177707},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.5,"restarts":0,"service":"db","state":"running","uptime_s":1062698},{"commit":null,"cpu_pct":2.77,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.4,"restarts":25,"service":"harvester","state":"running","uptime_s":1628},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":177746},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":206.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":177760},{"commit":null,"cpu_pct":101.34,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1008.0,"restarts":15,"service":"research","state":"running","uptime_s":177706},{"commit":"efc9857b8379","cpu_pct":2.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":382164}],"cron":{"lab_ops":{"at":"2026-10-30T23:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T23:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-30T23:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T23:36:12+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T23:36:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
