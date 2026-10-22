# VPS · 2026-10-22 18:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 18m · restarts 4 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 2h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 22m · restarts 26 · CPU 0.7% · mem 107 MiB of 256 MiB (42%)
- **db** running (healthy) · up 4d 2h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 0m · restarts 14 · CPU 1.4% · mem 438 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 4h 22m · restarts 4 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 23m · restarts 4 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 4h 22m · restarts 4 · CPU 0.0% · mem 288 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 8h 12m · restarts 0 · CPU 4.3% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 6737cab (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 18:33 UTC (0m ago) · HEAD last moved 10-22 18:23 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 18:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 18:30 UTC (3m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-22 18:07 UTC (26m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 18:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 18:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T18:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"6737cab","head_moved":"2026-10-22T18:23:22+00:00","last_fetch":"2026-10-22T18:33:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":15491},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":353320},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":107.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":15757},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":353320},{"commit":null,"cpu_pct":1.35,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":438.0,"restarts":14,"service":"harvester","state":"running","uptime_s":26},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":15756},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":15788},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":287.9,"restarts":4,"service":"research","state":"running","uptime_s":15748},{"commit":"efc9857b8379","cpu_pct":4.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.4,"restarts":0,"service":"trader","state":"running","uptime_s":29536}],"cron":{"lab_ops":{"at":"2026-10-22T18:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T18:30:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-22T18:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T18:33:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T18:33:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
