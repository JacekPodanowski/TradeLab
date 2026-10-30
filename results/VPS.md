# VPS · 2026-10-30 00:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 2h · restarts 50 · CPU 0.6% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 11d 8h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 49m · restarts 11 · CPU 3.1% · mem 499 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 1d 2h · restarts 15 · CPU 0.8% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 2h · restarts 15 · CPU 0.0% · mem 177 MiB of 320 MiB (55%)
- **research** running · up 1d 2h · restarts 15 · CPU 111.3% · mem 978 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 4.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.9 of 95.8 GB used

## Checkout
- main @ 62909aa (code 8e000b2) · behind main 0 (as of the last fetch) · 17 changed tracked file(s)
- last fetch 10-30 00:31 UTC (0m ago) · HEAD last moved 10-30 00:22 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 00:31 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 00:30 UTC (1m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-30 00:07 UTC (24m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 00:31 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader b6ba1d0ce3cd · Lab b6ba1d0ce3cd · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 00:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T00:32:01+00:00","checkout":{"behind":0,"branch":"main","changed":17,"code_commit":"8e000b2","commit":"62909aa","head_moved":"2026-10-30T00:22:51+00:00","last_fetch":"2026-10-30T00:31:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":94430},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":979598},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":94607},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.8,"restarts":0,"service":"db","state":"running","uptime_s":979598},{"commit":null,"cpu_pct":3.13,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":498.8,"restarts":11,"service":"harvester","state":"running","uptime_s":2949},{"commit":null,"cpu_pct":0.79,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":94645},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":177.2,"restarts":15,"service":"lab-sync","state":"running","uptime_s":94660},{"commit":null,"cpu_pct":111.26,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":977.8,"restarts":15,"service":"research","state":"running","uptime_s":94606},{"commit":"efc9857b8379","cpu_pct":4.74,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.3,"restarts":0,"service":"trader","state":"running","uptime_s":299064}],"cron":{"lab_ops":{"at":"2026-10-30T00:31:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T00:30:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-30T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T00:31:27+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b6ba1d0ce3cd","bundle_pending":null,"lab_bundle":"b6ba1d0ce3cd","last_ok":"2026-10-30T00:31:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
