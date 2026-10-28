# VPS · 2026-10-28 01:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 9m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 8h · restarts 0 · CPU 4.1% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 10m · restarts 44 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 1h 24m · restarts 3 · CPU 11.0% · mem 505 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 2h 10m · restarts 9 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 11m · restarts 9 · CPU 0.0% · mem 158 MiB of 256 MiB (62%)
- **research** running · up 2h 10m · restarts 9 · CPU 1.9% · mem 2062 MiB of 4096 MiB (50%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 8.5% · mem 213 MiB of 512 MiB (42%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ b3319d8 (code 5b1d600) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-28 01:23 UTC (0m ago) · HEAD last moved 10-28 01:18 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 01:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 01:20 UTC (3m ago), exit 0, 5.5 s
- trader_autodeploy: last 10-28 01:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 01:23 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 01:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T01:24:04+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"5b1d600","commit":"b3319d8","head_moved":"2026-10-28T01:18:46+00:00","last_fetch":"2026-10-28T01:23:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":7784},{"commit":null,"cpu_pct":4.1,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":809921},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":44,"service":"dashboard","state":"running","uptime_s":7845},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":809921},{"commit":null,"cpu_pct":11.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":504.6,"restarts":3,"service":"harvester","state":"running","uptime_s":5070},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":9,"service":"lab-api","state":"running","uptime_s":7841},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":157.6,"restarts":9,"service":"lab-sync","state":"running","uptime_s":7860},{"commit":null,"cpu_pct":1.92,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2062.3,"restarts":9,"service":"research","state":"running","uptime_s":7852},{"commit":"efc9857b8379","cpu_pct":8.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.7,"restarts":0,"service":"trader","state":"running","uptime_s":129387}],"cron":{"lab_ops":{"at":"2026-10-28T01:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T01:20:06+00:00","exit":0,"seconds":5.5},"trader_autodeploy":{"at":"2026-10-28T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T01:23:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T01:23:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
