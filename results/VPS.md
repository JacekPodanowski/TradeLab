# VPS · 2026-10-30 11:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 19h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 13h · restarts 50 · CPU 0.7% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 19h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 0m · restarts 17 · CPU 215.4% · mem 528 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 1d 13h · restarts 15 · CPU 0.4% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 202 MiB of 320 MiB (63%)
- **research** running · up 1d 13h · restarts 15 · CPU 0.0% · mem 818 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 22h · restarts 0 · CPU 5.7% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 5c1cd83 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 11:52 UTC (0m ago) · HEAD last moved 10-30 11:38 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 11:52 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 11:50 UTC (2m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-30 11:07 UTC (45m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 11:52 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 11:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T11:53:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"5c1cd83","head_moved":"2026-10-30T11:38:14+00:00","last_fetch":"2026-10-30T11:52:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":178.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":135291},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1020458},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":135467},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.2,"restarts":0,"service":"db","state":"running","uptime_s":1020458},{"commit":null,"cpu_pct":215.44,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":528.2,"restarts":17,"service":"harvester","state":"running","uptime_s":10},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.3,"restarts":15,"service":"lab-api","state":"running","uptime_s":135505},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":202.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":135520},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":817.8,"restarts":15,"service":"research","state":"running","uptime_s":135466},{"commit":"efc9857b8379","cpu_pct":5.74,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.2,"restarts":0,"service":"trader","state":"running","uptime_s":339924}],"cron":{"lab_ops":{"at":"2026-10-30T11:52:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T11:50:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-30T11:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T11:52:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T11:52:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
