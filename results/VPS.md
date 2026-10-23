# VPS · 2026-10-23 12:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22h 38m · restarts 4 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22h 42m · restarts 26 · CPU 0.7% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 34m · restarts 21 · CPU 25.6% · mem 406 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 22h 42m · restarts 4 · CPU 0.2% · mem 56 MiB of 256 MiB (22%)
- **lab-sync** running · up 22h 43m · restarts 4 · CPU 0.0% · mem 135 MiB of 256 MiB (53%)
- **research** running · up 22h 42m · restarts 4 · CPU 0.2% · mem 592 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 3.9% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 3d4ab23 (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 12:53 UTC (0m ago) · HEAD last moved 10-23 12:46 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 12:53 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 12:50 UTC (3m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-23 12:07 UTC (46m ago), exit 0, 0.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 12:53 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 12:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T12:54:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"3d4ab23","head_moved":"2026-10-23T12:46:59+00:00","last_fetch":"2026-10-23T12:53:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":81489},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":419318},{"commit":null,"cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":81755},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":419318},{"commit":null,"cpu_pct":25.64,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":406.3,"restarts":21,"service":"harvester","state":"running","uptime_s":2046},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.3,"restarts":4,"service":"lab-api","state":"running","uptime_s":81754},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":135.2,"restarts":4,"service":"lab-sync","state":"running","uptime_s":81786},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":591.5,"restarts":4,"service":"research","state":"running","uptime_s":81745},{"commit":"efc9857b8379","cpu_pct":3.85,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.1,"restarts":0,"service":"trader","state":"running","uptime_s":95533}],"cron":{"lab_ops":{"at":"2026-10-23T12:53:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T12:50:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-23T12:07:02+00:00","exit":0,"seconds":0.2}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T12:53:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T12:53:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
