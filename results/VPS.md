# VPS · 2026-10-24 03:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 5m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 11h · restarts 0 · CPU 8.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 8m · restarts 29 · CPU 0.2% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 5d 11h · restarts 0 · CPU 3.6% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 11m · restarts 30 · CPU 2.2% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1h 7m · restarts 7 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 8m · restarts 7 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 1h 7m · restarts 7 · CPU 0.0% · mem 327 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 1d 17h · restarts 0 · CPU 1.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 9fdd102 (code d9829a8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 03:25 UTC (0m ago) · HEAD last moved 10-24 03:20 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 03:25 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-24 03:25 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-24 03:07 UTC (18m ago), exit 0, 2.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 03:25 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 03:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T03:26:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d9829a8","commit":"9fdd102","head_moved":"2026-10-24T03:20:29+00:00","last_fetch":"2026-10-24T03:25:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":3907},{"commit":null,"cpu_pct":8.05,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":471639},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":29,"service":"dashboard","state":"running","uptime_s":4082},{"commit":null,"cpu_pct":3.65,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.2,"restarts":0,"service":"db","state":"running","uptime_s":471639},{"commit":null,"cpu_pct":2.24,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.6,"restarts":30,"service":"harvester","state":"running","uptime_s":703},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":4075},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.1,"restarts":7,"service":"lab-sync","state":"running","uptime_s":4116},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":326.6,"restarts":7,"service":"research","state":"running","uptime_s":4067},{"commit":"efc9857b8379","cpu_pct":1.18,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.1,"restarts":0,"service":"trader","state":"running","uptime_s":147855}],"cron":{"lab_ops":{"at":"2026-10-24T03:25:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-24T03:25:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-24T03:07:04+00:00","exit":0,"seconds":2.8}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T03:25:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T03:25:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
