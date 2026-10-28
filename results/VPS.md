# VPS · 2026-10-28 02:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 3m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 4m · restarts 44 · CPU 0.5% · mem 60 MiB of 256 MiB (24%)
- **db** running (healthy) · up 9d 9h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 22m · restarts 4 · CPU 0.0% · mem 12 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 3h 4m · restarts 9 · CPU 0.2% · mem 54 MiB of 192 MiB (28%)
- **lab-sync** running · up 3h 5m · restarts 9 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 3h 4m · restarts 9 · CPU 236.4% · mem 1916 MiB of 4096 MiB (47%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 5.2% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.8 of 95.8 GB used

## Checkout
- main @ 280b185 (code 5b1d600) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 02:17 UTC (0m ago) · HEAD last moved 10-28 02:06 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 02:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 02:15 UTC (3m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-28 02:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 02:17 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 70 task(s), about 0.1 h · status 10-28 02:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T02:18:08+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5b1d600","commit":"280b185","head_moved":"2026-10-28T02:06:13+00:00","last_fetch":"2026-10-28T02:17:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.7,"restarts":9,"service":"analyzer","state":"running","uptime_s":11028},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":813164},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":60.5,"restarts":44,"service":"dashboard","state":"running","uptime_s":11088},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.6,"restarts":0,"service":"db","state":"running","uptime_s":813164},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.1,"restarts":4,"service":"harvester","state":"running","uptime_s":1352},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":54.2,"restarts":9,"service":"lab-api","state":"running","uptime_s":11085},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.4,"restarts":9,"service":"lab-sync","state":"running","uptime_s":11104},{"commit":null,"cpu_pct":236.37,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1915.9,"restarts":9,"service":"research","state":"running","uptime_s":11096},{"commit":"efc9857b8379","cpu_pct":5.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.2,"restarts":0,"service":"trader","state":"running","uptime_s":132630}],"cron":{"lab_ops":{"at":"2026-10-28T02:17:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T02:15:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-28T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":70,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T02:18:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T02:17:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
