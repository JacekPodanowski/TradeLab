# VPS · 2026-10-23 12:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21h 54m · restarts 4 · CPU 0.0% · mem 166 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 4d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21h 58m · restarts 26 · CPU 50.5% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 19h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 2h 20m · restarts 20 · CPU 7.2% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 21h 58m · restarts 4 · CPU 0.2% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 21h 59m · restarts 4 · CPU 0.5% · mem 127 MiB of 256 MiB (49%)
- **research** running · up 21h 58m · restarts 4 · CPU 0.0% · mem 588 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 126.1% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 5a88a5b (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 12:09 UTC (0m ago) · HEAD last moved 10-23 12:00 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 12:09 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-23 12:10 UTC (-1m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-23 12:07 UTC (3m ago), exit 0, 0.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 12:09 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 12:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T12:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"5a88a5b","head_moved":"2026-10-23T12:00:11+00:00","last_fetch":"2026-10-23T12:09:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.7,"restarts":4,"service":"analyzer","state":"running","uptime_s":78851},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":416680},{"commit":null,"cpu_pct":50.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":79118},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":416680},{"commit":null,"cpu_pct":7.22,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.5,"restarts":20,"service":"harvester","state":"running","uptime_s":8414},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":79116},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":79149},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":587.6,"restarts":4,"service":"research","state":"running","uptime_s":79108},{"commit":"efc9857b8379","cpu_pct":126.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.3,"restarts":0,"service":"trader","state":"running","uptime_s":92896}],"cron":{"lab_ops":{"at":"2026-10-23T12:09:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-23T12:10:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-23T12:07:02+00:00","exit":0,"seconds":0.2}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T12:09:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T12:09:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
