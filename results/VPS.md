# VPS · 2026-10-22 22:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 58m · restarts 4 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 8h 2m · restarts 26 · CPU 0.3% · mem 101 MiB of 256 MiB (40%)
- **db** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 10m · restarts 15 · CPU 2.2% · mem 415 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 8h 2m · restarts 4 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8h 3m · restarts 4 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 8h 2m · restarts 4 · CPU 0.1% · mem 341 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 11h 52m · restarts 0 · CPU 2.6% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ ef42e1a (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 22:13 UTC (0m ago) · HEAD last moved 10-22 22:04 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 22:13 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 22:10 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-22 22:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 22:13 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 22:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T22:14:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"ef42e1a","head_moved":"2026-10-22T22:04:49+00:00","last_fetch":"2026-10-22T22:13:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":28689},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":366518},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.4,"restarts":26,"service":"dashboard","state":"running","uptime_s":28956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":366518},{"commit":null,"cpu_pct":2.21,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":414.6,"restarts":15,"service":"harvester","state":"running","uptime_s":4219},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":28954},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":28986},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":340.6,"restarts":4,"service":"research","state":"running","uptime_s":28946},{"commit":"efc9857b8379","cpu_pct":2.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":42734}],"cron":{"lab_ops":{"at":"2026-10-22T22:13:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T22:10:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-22T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T22:13:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T22:13:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
